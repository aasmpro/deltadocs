---
icon: lucide/table-2
---

# Data tables

Write tables with pipes and a header separator. DeltaDocs adds sorting controls to column headers.

## Borders and colors

Data tables use [`theme.style.border`](../../themes/customization.md#set-site-borders)
for the outer border, internal row and column separators, and corner radius.
Shared cell edges use one configured border width. Header and bottom cell
corners fit inside the rounded outer border instead of covering it.
Code line-number layout tables are excluded from these data-table rules.

Headers use the primary background tint by default. Body text and the page-colored table
background retain their palette colors. An omitted border `color` follows the
active text color; an explicit palette or hex border color uses
`theme.palette.colored_fg_tint`. Set `border.size = "0"` to remove both outer
and inner borders. These settings apply to data tables inside tabs as well;
sorting and keyboard controls keep their existing behavior.

Set the header background in `deltadocs.toml`:

```toml
[theme.palette]
table_header_bg = { dark = "dark-2", light = "light-2" }
```

Use a palette color name or hex color, shared across modes or supplied as both
`dark` and `light`. Omit `table_header_bg` to keep the site header tint. This
setting also applies to data tables inside tabs; code line-number gutters use
[`code_header_bg`](code-blocks.md#colors-and-borders) instead.
See [component backgrounds](../../themes/colors.md#component-backgrounds).

## Examples

### Using data tables

Select **Method** or **Description** to sort by that column. With a keyboard, Tab to the column's sort button and press Enter or Space. Activate the same column again to reverse the order.

=== "Preview"

    | Method   | Description                          |
    | -------- | ------------------------------------ |
    | `GET`    | :material-check:     Fetch resource  |
    | `PUT`    | :material-check-all: Update resource |
    | `DELETE` | :material-close:     Delete resource |

=== "Code"

    ``` markdown
    | Method   | Description                          |
    | -------- | ------------------------------------ |
    | `GET`    | :material-check:     Fetch resource  |
    | `PUT`    | :material-check-all: Update resource |
    | `DELETE` | :material-close:     Delete resource |
    ```


### Column alignment
=== "Preview"

    === "Left"

        | Method   | Description                          |
        | :------- | :----------------------------------- |
        | `GET`    | :material-check:     Fetch resource  |
        | `PUT`    | :material-check-all: Update resource |
        | `DELETE` | :material-close:     Delete resource |

    === "Center"

        |  Method  |             Description              |
        | :------: | :----------------------------------: |
        |  `GET`   | :material-check:     Fetch resource  |
        |  `PUT`   | :material-check-all: Update resource |
        | `DELETE` | :material-close:     Delete resource |

    === "Right"

        |   Method |                          Description |
        | -------: | -----------------------------------: |
        |    `GET` |  :material-check:     Fetch resource |
        |    `PUT` | :material-check-all: Update resource |
        | `DELETE` | :material-close:     Delete resource |

=== "Code"

    ``` markdown
    === "Left"

        | Method   | Description                          |
        | :------- | :----------------------------------- |
        | `GET`    | :material-check:     Fetch resource  |
        | `PUT`    | :material-check-all: Update resource |
        | `DELETE` | :material-close:     Delete resource |

    === "Center"

        |  Method  |             Description              |
        | :------: | :----------------------------------: |
        |  `GET`   | :material-check:     Fetch resource  |
        |  `PUT`   | :material-check-all: Update resource |
        | `DELETE` | :material-close:     Delete resource |

    === "Right"

        |   Method |                          Description |
        | -------: | -----------------------------------: |
        |    `GET` |  :material-check:     Fetch resource |
        |    `PUT` | :material-check-all: Update resource |
        | `DELETE` | :material-close:     Delete resource |
    ```
