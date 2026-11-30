# Riparian Planting Suitability – Example Notes

This is a realistic worked example you can adapt with your own data.

## Suggested Input Layers

1. **Distance to waterway**  
   Create with Euclidean Distance from a stream/river network.  
   Lower distance = higher suitability (tool will reclassify).

2. **Slope**  
   Derive from a DEM (Slope tool).  
   Lower slope generally preferred.

3. **Existing native vegetation**  
   Binary or percent cover raster.  
   Lower existing cover = higher priority.

4. **Soil drainage**  
   From soil maps, reclassified so better drained = higher score.

5. **Flood hazard**  
   Invert so low hazard = high suitability score.

## Recommended Weights (starting point)

```
0.35, 0.20, 0.15, 0.15, 0.15
```

Adjust with subject-matter experts. The relative values matter more than whether they sum to 1.

## Hard Constraints

Create a constraint mask (or use Erase) for:
- Significant Natural Areas / protected land
- Existing buildings + buffer
- Slopes steeper than 25 degrees
- Cultural or archaeological sites (if applicable)

Apply the mask before or after the weighted sum.

## After Running

- Check the `_log.txt` file for audit trail.
- Use the Suitability Modeler if you want stakeholders to experiment with weights interactively.
- Extract areas above a threshold (e.g. top 20 %) as candidate polygons.
