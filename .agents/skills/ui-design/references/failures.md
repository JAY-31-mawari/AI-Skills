# UI failures

| Failure in production | Prevention | Proof |
|---|---|---|
| Long names or translations break the layout | Wrap or truncate with a full value available | Render with 100+ character and empty values |
| Content jumps when data arrives | Skeleton and media with fixed dimensions | CLS under 0.1 |
| Flash of spinner on fast networks | Delay the indicator by about 300 ms | Test on fast and slow throttling |
| Dark mode or zoom unreadable | Tokens for both themes, relative units | Contrast check at 200% zoom |
| Animation makes people unwell | Honour reduced motion | Emulate reduced motion |
