# ArcGIS Pro Site Suitability Tool

Parameterised ArcPy script tool for multi-criteria site suitability analysis in ArcGIS Pro.

Supports automatic reclassification, weighted sum, environment control from an Area of Interest, and full run logging.

## Wake Riparian Poster

![Wake Riparian Poster](images/Wake_Riparian_Poster_A0.png)

## Features

- Accepts any number of input criterion rasters + matching weights
- Optional automatic reclassification (Equal Interval, Quantile, Natural Breaks)
- Clips / masks to an Area of Interest
- Writes a sidecar log of all settings used
- Designed to be wrapped in an ArcGIS Pro Script Tool and optionally a Task

## Script Tool Parameters

Set these up when you create the Script Tool in a toolbox:

| Order | Name                | Data Type      | Type     | MultiValue | Notes                                      |
|-------|---------------------|----------------|----------|------------|--------------------------------------------|
| 0     | Area of Interest    | Feature Layer  | Required | No         | Polygon that defines analysis extent/mask  |
| 1     | Input Rasters       | Raster Layer   | Required | Yes        | Suitability criteria                       |
| 2     | Reclass Method      | String         | Optional | No         | Equal Interval / Quantile / Natural Breaks |
| 3     | Number of Classes   | Long           | Optional | No         | Default 9                                  |
| 4     | Weights             | Double         | Required | Yes        | One weight per input raster                |
| 5     | Output Raster       | Raster Dataset | Required | Output     |                                            |
| 6     | Cell Size           | Double         | Optional | No         | Uses first raster if blank                 |

## Worked Example – Native Riparian Planting

**Goal**: Find the most suitable locations for native riparian planting to improve water quality.

### Criteria & Weights

| Criterion                  | Weight | Why                                      |
|---------------------------|--------|------------------------------------------|
| Distance to waterway      | 0.35   | Closer = greater water-quality benefit   |
| Slope                     | 0.20   | Gentler slopes preferred                 |
| Existing native cover     | 0.15   | Prioritise low existing cover            |
| Soil drainage             | 0.15   | Better drainage supports establishment   |
| Flood hazard (inverse)    | 0.15   | Avoid highest hazard zones               |

Hard constraints (apply as a mask or erase beforehand): Significant Natural Areas, infrastructure buffers, slopes > 25°.

### How to run

1. Prepare your criterion rasters (or let the tool reclassify them).
2. Add the script as a Script Tool using the parameters above.
3. Set:
   - AOI = your catchment polygon
   - Input the five rasters
   - Weights = 0.35, 0.20, 0.15, 0.15, 0.15
   - Reclass Method = Natural Breaks (or Equal Interval)
   - Classes = 9
4. Run.

Higher values in the output = more suitable. The tool also writes a `_log.txt` file next to the output recording every setting used.

### Next steps after the tool

- Symbolise the result (green = high suitability).
- Convert top cells to polygons for field checks.
- Load the same criteria into the **Suitability Modeler** for live weight exploration with stakeholders.
- Publish the final surface as a web layer.

## Interview / Talking Point

> I built a parameterised ArcPy script tool for site suitability. For a riparian planting assessment we combined five weighted criteria. The tool handled AOI clipping, automatic reclassification, weighted sum and full logging. Analyses that previously took hours could be re-run in minutes for new areas or weight scenarios, and I wrapped it in a Pro Task so the wider team could run it consistently.

## Requirements

- ArcGIS Pro with Spatial Analyst extension
- ArcPy

## License

MIT – feel free to adapt for your own projects.
