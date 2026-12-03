Hi team,

Indra OCR 1.2 has been released, scoring 78.9 on OmniParseBench, which is a 6% improvement over the previous version.

This update mainly focuses on math extraction, orientation handling, and table parsing. It also introduces word-level bounding box extraction and fixes some existing extraction issues.

Based on my testing so far:

- Double-layer extraction: In auto mode, Indra OCR sometimes extracted the same content twice when both text and image layers were present in a PDF. This issue appears to be resolved in the latest version.
- Word-level bounding boxes: Word-level coordinate extraction is now supported and working reasonably well, although the coordinates are not yet 100% accurate.
- Math extraction: Although there are improvements in math extraction, they do not provide a significant accuracy improvement for our use case.
- Orientation handling: The orientation issues we previously faced are now handled successfully in most cases.
- Table parsing: The latest version also shows improvements in table parsing.

Takeaways:

- The duplicate extraction issue in auto mode appears to be fixed.
- Orientation handling has improved significantly for the cases tested.
- Word-level bounding box extraction is available, but still needs some accuracy improvements.
- Math extraction improvements do not have a significant impact on our current use case.
