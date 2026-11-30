"""
Parameterised Site Suitability Tool for ArcGIS Pro
Multi-criteria analysis with optional automatic reclassification.

Designed as a Script Tool. See README for parameter setup and example.
"""

import arcpy
from arcpy.sa import *
import datetime
import os

def reclassify_to_scale(in_raster, method, num_classes):
    """Reclassify raster to 1..num_classes using Slice."""
    try:
        method_map = {
            "Equal Interval": "EQUAL_INTERVAL",
            "Quantile": "EQUAL_AREA",
            "Natural Breaks": "NATURAL_BREAKS"
        }
        slice_method = method_map.get(method, "EQUAL_INTERVAL")
        return Slice(Raster(in_raster), int(num_classes), slice_method)
    except Exception as e:
        arcpy.AddWarning(f"Reclassification failed ({e}). Using original values.")
        return Raster(in_raster)

def main():
    try:
        aoi = arcpy.GetParameterAsText(0)
        input_rasters = arcpy.GetParameter(1)          # list
        reclass_method = arcpy.GetParameterAsText(2) or "Natural Breaks"
        num_classes = arcpy.GetParameter(3) or 9
        weights = arcpy.GetParameter(4)                # list of floats
        output_raster = arcpy.GetParameterAsText(5)
        cell_size = arcpy.GetParameter(6)

        arcpy.AddMessage("=== Site Suitability Analysis ===")

        if not input_rasters or len(input_rasters) != len(weights):
            arcpy.AddError("Provide the same number of input rasters and weights.")
            return

        if arcpy.CheckExtension("Spatial") != "Available":
            arcpy.AddError("Spatial Analyst extension is required.")
            return
        arcpy.CheckOutExtension("Spatial")

        # Environment
        arcpy.env.overwriteOutput = True
        arcpy.env.snapRaster = input_rasters[0]
        arcpy.env.extent = aoi
        arcpy.env.mask = aoi

        if not cell_size or cell_size == 0:
            cell_size = float(arcpy.GetRasterProperties_management(input_rasters[0], "CELLSIZEX").getOutput(0))
        arcpy.env.cellSize = cell_size

        arcpy.AddMessage(f"Cell size: {cell_size} | Classes: {num_classes} | Method: {reclass_method}")

        weighted_rasters = []
        log_lines = [
            f"Run time: {datetime.datetime.now().isoformat()}",
            f"AOI: {aoi}",
            f"Reclass method: {reclass_method}",
            f"Number of classes: {num_classes}",
            f"Cell size: {cell_size}",
            "Criteria:"
        ]

        for ras, weight in zip(input_rasters, weights):
            arcpy.AddMessage(f"Processing: {ras} (weight={weight})")
            reclassed = reclassify_to_scale(ras, reclass_method, num_classes)
            weighted = reclassed * float(weight)
            weighted_rasters.append(weighted)
            log_lines.append(f"  - {ras} | weight = {weight}")

        arcpy.AddMessage("Calculating weighted sum...")
        suitability = CellStatistics(weighted_rasters, "SUM", "DATA")
        suitability.save(output_raster)

        # Sidecar log
        log_path = os.path.splitext(output_raster)[0] + "_log.txt"
        try:
            with open(log_path, "w", encoding="utf-8") as f:
                f.write("\n".join(log_lines))
            arcpy.AddMessage(f"Log written: {log_path}")
        except Exception as e:
            arcpy.AddWarning(f"Could not write log file: {e}")

        arcpy.AddMessage(f"Success. Output raster: {output_raster}")

    except Exception as e:
        arcpy.AddError(f"Tool failed: {str(e)}")
        raise
    finally:
        try:
            arcpy.CheckInExtension("Spatial")
        except Exception:
            pass

if __name__ == "__main__":
    main()
