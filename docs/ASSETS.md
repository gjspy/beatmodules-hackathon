# 2D media lab, character and evidence

Use the **R9-haircut child** as the only character and player sprite. Draw an original fictional sprite. Make the haircut silhouette readable from a top-down or slight three-quarter 2D view. One idle frame and a simple facing indicator are enough for the first playable build. Leave portraits, crowds and additional characters out of scope.

Build one shared media lab with four labeled stations across both cases. Use warm desk colors, cool walls, and clear paths. Treat the image and article as things the player can read on screen, with optional visual polish after the mechanics work.

| Element | Suggested logical position |
| --- | --- |
| Play area | 960 × 540 canvas, with x 64–896 and y 96–472 for walking. Reserve the top strip for the objective and bottom for the interaction hint. |
| Claim stations | Image post at (260, 235) and shared article at (260, 380). |
| Source stations | Image archive at (700, 235) and official event schedule at (700, 380). |
| Player spawn | (450, 340), with an open lane between stations. Use approximately 48 logical pixels for interaction range. |

Draw furniture, screens and evidence markers with rectangles and clear labels. Separate colliders from artwork. Use only the relevant pair of stations per case. Indicate interaction availability with text and an outline.

## Evidence graphics

- Draw one original bridge scene and make a deliberately edited copy from it. Keep a distinctive landmark visible, such as a striped railing, so the player can match the images. Caption both with fictional source and date, and provide equivalent written descriptions.
- Render the article and the original fair schedule as real in-game text. Make headline, body and date distinct, and allow keyboard scrolling. Keep comparison readable at the minimum supported window size.
- Timebox custom art to 20 minutes. Use simple shapes, a single haircut silhouette and rendered text as fallback. Keep approved reference originals in the ignored `reference-local/` folder.
- Use local, approved assets. In credits record creator, source URL, licence, modifications and required attribution. Mark the evidence as fictional outside the investigation so screenshots are not mistaken for real news.
