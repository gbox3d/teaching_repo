---
marp: true
theme: default
paginate: true
header: Mobile Programming · UI Workshop
footer: LinearLayout in 3 Hours · 10 Blocks and 3 Examples
---

# UI Workshop: 10 LinearLayout Blocks and 3 Applied Examples

On one scrolling screen, you stack one **block** per attribute, in order. At the end of each part, you build one **applied example** with the attributes from that part.
You write XML only. You do not change any Kotlin code.

| Part | Blocks | Applied example |
|---|---|---|
| 1 | 1 Stacking horizontally and sizes · 2 Stacking vertically and match_parent · 3 padding and margin | Example 1 Login screen |
| 2 | 4 Splitting with weight · 5 The difference between 0dp and wrap_content · 6 Vertical weight and weightSum · 7 gravity · 8 layout_gravity | Example 2 Calculator keypad |
| 3 | 9 visibility · 10 LinearLayout inside LinearLayout | Example 3 Profile card list |

---

# Today's 3 Hours

| Part | Time | Activity |
|---|---|---|
| Part 1 | 60 min | New project, reading XML, scroll frame, Blocks 1–3, Example 1 login screen |
| Part 2 | 60 min | Blocks 4–8, Example 2 calculator keypad |
| Part 3 | 60 min | Blocks 9–10, Example 3 profile card list, wrap-up, submission |

- You make only one project. In all three parts, you keep adding to the same `activity_main.xml`.
- Breaks between parts follow the class schedule.

---

# How to Learn Each Block

1. **Concept**: See what the attribute does from the diagram and numbers on the slide.
2. **Source**: Read the block code line by line.
3. **Type and run**: Paste in the block, run it, and check the result.
4. **Try a change**: **Before** you change one attribute, write your prediction in the lab sheet table. Then run it and write the actual result.
5. Undo the change and move on to the next block.

The numbers (dp) on the result slides are from this class's emulator (screen width 411dp). On a different phone the numbers may differ, but the proportions and layout stay the same.

---

# Part 1 — Stacking, Sizes, Spacing, and a Login Screen

| Time | Activity |
|---|---|
| 0–10 min | New project, the two files that build the screen |
| 10–20 min | Reading XML, Code·Split·Design views, scroll frame, block titles |
| 20–30 min | Block 1: Stacking horizontally and sizes |
| 30–38 min | Block 2: Stacking vertically and match_parent |
| 38–46 min | Block 3: padding and margin |
| 46–60 min | Example 1: Login screen |

---

## Part 1 · 0–10 min — Create a New Project

1. **File › New › New Project**
2. **Phone and Tablet** → **Empty Views Activity** → **Next**
3. Name `LinearLayoutLab`, Language **Kotlin**, other fields as in Week 1 → **Finish**
4. When the progress bar at the bottom (Gradle sync) finishes, **Run ▶** → check `Hello World!`

Not **Empty Activity**. Only **Empty Views Activity** creates `activity_main.xml`.
The Package name is filled in automatically as `com.example.linearlayoutlab`.

---

## Part 1 · 0–10 min — Two Files That Build the Screen

| File | What it does | Today |
|---|---|---|
| `app › res › layout › activity_main.xml` | Describes **what** goes on the screen and **how** | You edit only this file |
| `app › kotlin+java › ... › MainActivity.kt` | Describes what to do when the app starts | Leave it as is |

```kotlin
setContentView(R.layout.activity_main)
```

- This line in `MainActivity.kt` turns `activity_main.xml` into the screen.
- The XML file name `activity_main` becomes `R.layout.activity_main` in code.

---

## Part 1 · 10–20 min ① — Reading XML: Tags and Attributes

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:orientation="vertical">

    <TextView
        android:text="A" />

</LinearLayout>
```

- Something opened with angle brackets, like `<LinearLayout ...>`, is a **tag**. Each `name="value"` inside it is an **attribute**.
- A tag with children opens with `>` and closes with `</LinearLayout>`. A tag without children closes at once with `/>`.
- A tag inside another tag is a **child**, and the tag around it is the **parent**. In the code above, TextView is a child of LinearLayout.
- The `android:` in front of an attribute name marks it as an attribute defined by Android.

---

## Part 1 · 10–20 min ② — Code·Split·Design Views

When you open `activity_main.xml`, there are three view buttons at the top right.

| View | What you see | When to use it |
|---|---|---|
| **Code** | XML text only | When you type code |
| **Split** | XML and preview side by side | When you want to see the result as you type |
| **Design** | Preview and Component Tree | When you check the screen structure |

- Click a View in the preview to jump to its line in the XML. Click an XML line, and that View gets an outline in the preview.
- The **Component Tree** shows parent-child relationships as a tree.
- The preview may look a little different from the emulator. Do the final check with **Run ▶**.

---

## Part 1 · 10–20 min ③ — Scroll Frame

`activity_main.xml` → **Code** → delete everything and type:

```xml
<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/main"
    android:layout_width="match_parent"
    android:layout_height="match_parent">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:padding="16dp">

        <!-- Add the blocks here, one after another -->

    </LinearLayout>

</ScrollView>
```

---

## Part 1 · 10–20 min ③ — Rules of the Scroll Frame

- `ScrollView` lets you scroll up and down when the content is taller than the screen.
- `ScrollView` has **only one** child. Put all blocks in the inner vertical LinearLayout. If you add a second child, the app closes as soon as it starts.
- The inner LinearLayout's height is `wrap_content`. It grows with every block you add, and it scrolls once it is taller than the screen.
- Do not delete `android:id="@+id/main"`. `MainActivity.kt` finds the outer frame by this name.
- The template code in `MainActivity.kt` resets the padding of the outer frame (`ScrollView`) to the sizes of the status bar and navigation bar. That is why the 16dp space at the screen edges goes on the inner LinearLayout.

---

## Part 1 · 10–20 min ④ — Every Block Title Looks the Same

```xml
<!-- Block 1: Stacking Horizontally and Sizes -->
<TextView
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:layout_marginTop="24dp"
    android:text="1. Stacking Horizontally and Sizes"
    android:textSize="20sp"
    android:textStyle="bold" />
```

- For each block, first add one comment line and a title TextView. Copy them and change only the text.
- Add block code at the `<!-- Add the blocks here, one after another -->` spot, that is, right above the inner `</LinearLayout>`.
- `<!-- ... -->` is a **comment**. It does not appear on screen, and it marks where each block is in the file.

---

## Part 1 · 20–30 min Block 1 — Concept: Stacking Direction and Sizes

```text
orientation="horizontal"           orientation="vertical"

[ A ][ B ][ C ]                    [ A ]
                                   [ B ]
                                   [ C ]
```

| Size value | Meaning |
|---|---|
| `wrap_content` | Fits the content (text) |
| A fixed value like `100dp` | Exactly the size you write, whatever the content |
| `match_parent` | As big as the parent |

- LinearLayout places its children in one direction, **in the order you add them**. It never wraps to the next line, even when space runs out.
- Every View **must** have `layout_width` and `layout_height`.

---

## Part 1 · 20–30 min Block 1 — Concept: dp and sp

- One dot on the screen is a **px**. Phones differ in how many px fit in the same area (density, dpi).
- **dp** is a unit that looks about the same real size at any density. `px = dp × (dpi ÷ 160)`.
- This class's emulator is 420dpi. 1dp is 2.625px, and a screen 1080px wide is about 411dp.
- **sp** is the unit for text size. It works like dp, but it grows when the user makes text larger in Settings.

| What | Unit | Example |
|---|---|---|
| Width, height, spacing | `dp` | `100dp`, `16dp` |
| Text size | `sp` | `20sp`, `24sp` |

---

## Part 1 · 20–30 min Block 1 — Source

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_marginTop="8dp"
    android:background="#EEEEEE"
    android:orientation="horizontal">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:background="#FFCDD2"
        android:text="A"
        android:textSize="24sp" />

    <!-- BBBB box: same as A, color #C8E6C9, text BBBB -->

    <TextView
        android:layout_width="100dp"
        android:layout_height="wrap_content"
        android:background="#BBDEFB"
        android:text="100dp"
        android:textSize="24sp" />

</LinearLayout>
```

---

## Part 1 · 20–30 min Block 1 — Result

```text
[A][BBBB][100dp   ]...........................
 16  59    100              204dp left (gray)
```

| View | `layout_width` | Actual width |
|---|---|---|
| Pink `A` | `wrap_content` | About 16dp (as wide as the letter A) |
| Green `BBBB` | `wrap_content` | About 59dp (as wide as BBBB) |
| Blue `100dp` | `100dp` | 100dp |
| Gray row | `match_parent` | 379dp (screen 411dp − 16dp padding on each side) |

- The background color shows the area a View takes up. When you study sizes, paint a background color and you see it right away.
- **Try a change**: set the gray row's `orientation` to `vertical`

---

## Part 1 · 30–38 min Block 2 — Concept: Stacking Vertically

```text
Gray column (orientation="vertical")
+-------------------------------------+
|[wrap_content]                       |   width: fits the text
|[match_parent                       ]|   width: fills the parent
|[200dp x 60dp     ]                  |   width 200dp, height 60dp
|                  |                  |
+-------------------------------------+
```

- In a vertical LinearLayout, children stack from top to bottom, and each child sets its own **width**.
- `match_parent` means "as big as the parent". The parent's size must be decided first, so the child can use that much.
- Height follows the same rule. If you fix it at `60dp`, it is 60dp whatever the text height.

---

## Part 1 · 30–38 min Block 2 — Source

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_marginTop="8dp"
    android:background="#EEEEEE"
    android:orientation="vertical">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:background="#FFCDD2"
        android:text="wrap_content"
        android:textSize="20sp" />

    <!-- Green: layout_width="match_parent", text match_parent -->
    <!-- Blue: layout_width="200dp", layout_height="60dp" -->

</LinearLayout>
```

For the green and blue boxes, copy the pink box and change only the size, color, and text. The full code is in the walkthrough.

---

## Part 1 · 30–38 min Block 2 — Result

| View | Width | Height |
|---|---|---|
| Pink `wrap_content` | About 121dp (as wide as the text) | As tall as the text |
| Green `match_parent` | 379dp (the whole gray column) | As tall as the text |
| Blue `200dp × 60dp` | 200dp | 60dp |

- The gray column's height is `wrap_content`, so it equals the heights of the three boxes added together.
- The gray column's width is `match_parent`, so it is 379dp: the screen width minus the padding.
- **Try a change**: set the gray column's `layout_width` to `wrap_content`. The parent now "fits the content". Predict what happens to the green box, which is "as big as the parent".

---

## Part 1 · 38–46 min Block 3 — Concept: padding and margin

```text
         margin (outside, not painted)
      +--------------------------------+
      |  padding (inside, painted)     |
      |      +--------------------+    |
      |      |  text              |    |
      |      +--------------------+    |
      +--------------------------------+   <- the View's border
```

| Attribute | Where | Background color | Size |
|---|---|---|---|
| `android:padding` | **Inside** the border | Painted | The View gets bigger |
| `android:layout_margin` | **Outside** the border | Not painted | The View stays the same, with a gap around it |

---

## Part 1 · 38–46 min Block 3 — Concept: Only One Side

| One side only | padding | margin |
|---|---|---|
| Top | `paddingTop` | `layout_marginTop` |
| Bottom | `paddingBottom` | `layout_marginBottom` |
| Start (left) | `paddingStart` | `layout_marginStart` |
| End (right) | `paddingEnd` | `layout_marginEnd` |
| Left and right | `paddingHorizontal` | `layout_marginHorizontal` |
| Top and bottom | `paddingVertical` | `layout_marginVertical` |

- Use `Start` and `End` instead of left and right. In languages that read right to left, they flip automatically.
- margin starts with `layout_` because it asks the parent to "leave space around me".
- The `layout_marginTop="24dp"` in each block title is the margin that separates the blocks.

---

## Part 1 · 38–46 min Block 3 — Source

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_marginTop="8dp"
    android:background="#EEEEEE"
    android:orientation="vertical">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:background="#FFCDD2"
        android:padding="24dp"
        android:text="padding 24dp"
        android:textSize="20sp" />

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_margin="24dp"
        android:background="#C8E6C9"
        android:text="margin 24dp"
        android:textSize="20sp" />

</LinearLayout>
```

---

## Part 1 · 38–46 min Block 3 — Result

```text
+---------------------------+
|[                    ]     |
|[    padding 24dp    ]     |   <- pink: 24dp around text is pink
|[                    ]     |
|                           |
|    [margin 24dp]          |   <- green: fits text, gray 24dp gap
|                           |
+---------------------------+
```

- The pink box grew by the padding, and that area is painted pink.
- The green box keeps its size, and gray gaps appear above it, below it, and to its left. The 24dp on the right is empty too, but you cannot see it because it blends into the leftover space.
- **Try a change**: change the green box's `android:layout_margin="24dp"` to `android:padding="24dp"`

---

## Part 1 · 46–60 min Example 1 — Login Screen Design

```text
+-----------------------+   gray vertical LinearLayout, padding 16dp
| Log In                |   TextView 28sp, bold
| [User ID____________] |   EditText, width match_parent
| [Password___________] |   EditText, width match_parent
| [       Log In      ] |   Button, width match_parent, height 56dp
| Find ID  Sign Up      |   horizontal LinearLayout + 2 TextViews
+-----------------------+
```

| Block used | Where |
|---|---|
| Block 1 | The link row at the bottom stacks horizontally, sized to the text (`wrap_content`) |
| Block 2 | The input fields and the button stack vertically, width `match_parent` |
| Block 3 | 16dp padding inside the box, `layout_marginTop` between fields |

---

## Part 1 · 46–60 min Example 1 — New View: EditText

```xml
<EditText
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_marginTop="16dp"
    android:hint="User ID"
    android:inputType="text" />
```

- **EditText** is a field where the user types text. Tap it and the keyboard comes up.
- `android:hint` is the faint guide text shown while the field is empty. It disappears when you start typing.
- `android:inputType` sets the keyboard type and how the text is shown. `text` is plain text, and `textPassword` hides the typed characters as dots.
- A yellow warning (autofillHints) may appear. The app still runs fine.

---

## Part 1 · 46–60 min Example 1 — Source ① Box and Input Fields

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_marginTop="8dp"
    android:background="#EEEEEE"
    android:orientation="vertical"
    android:padding="16dp">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Log In"
        android:textSize="28sp"
        android:textStyle="bold" />

    <!-- User ID EditText: the code from the previous slide -->
    <!-- Password EditText: marginTop 8dp, hint Password, inputType textPassword -->
```

---

## Part 1 · 46–60 min Example 1 — Source ② Button and Link Row

```xml
    <Button
        android:layout_width="match_parent"
        android:layout_height="56dp"
        android:layout_marginTop="16dp"
        android:text="Log In" />

    <LinearLayout
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="8dp"
        android:orientation="horizontal">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:padding="8dp"
            android:text="Find ID" />

        <!-- Sign Up TextView: same as above -->

    </LinearLayout>

</LinearLayout>
```

---

## Part 1 · 46–60 min Example 1 — Result

- The two input fields and the Log In button fill the width of the box (screen width − outer padding − box padding).
- Tap the User ID field and type something. In the Password field, the typed characters show as dots.
- Thanks to the 8dp padding, the two TextViews in the link row take up more space than their text. That makes them easier to tap with a finger.
- The button does nothing when you press it. Behavior is the job of Kotlin code, and it is outside the scope of this workshop.
- **Try a change**: set the Log In button's `layout_width` to `wrap_content`

---

# Part 2 — weight, gravity, layout_gravity, and a Calculator Keypad

| Part 1 review | In one line |
|---|---|
| `orientation` | Stacks children horizontally or vertically, in the order you add them |
| `wrap_content` · `dp` · `match_parent` | Fits the content · exactly what you write · as big as the parent |
| `padding` · `layout_margin` | Inside the border (painted) · outside (not painted) |

| Time | Activity |
|---|---|
| 0–10 min | Block 4: Splitting with weight |
| 10–18 min | Block 5: The difference between 0dp and wrap_content |
| 18–26 min | Block 6: Vertical weight and weightSum |
| 26–34 min | Block 7: gravity |
| 34–42 min | Block 8: layout_gravity |
| 42–60 min | Example 2: Calculator keypad |

---

## Part 2 · 0–10 min Block 4 — Concept: weight Splits the Leftover Space

LinearLayout sets the sizes of its children in two passes.

1. First it measures the children without weight, and the children whose size is not `0dp` even though they have weight.
2. It subtracts everything from step 1 from the parent's size, and shares the **leftover space** by weight ratio.

```text
leftover = parent width − (sum of sizes measured first)
my share = leftover × (my weight ÷ total weight)

parent 379dp, all three boxes 0dp, weight 1 · 1 · 2
leftover = 379 − 0 = 379dp
shares   = 379 × 1/4, 379 × 1/4, 379 × 2/4 = about 95dp, 95dp, 190dp
```

- In a horizontal row, weight splits the **width**. That is why you leave `layout_width` empty as `0dp`.

---

## Part 2 · 0–10 min Block 4 — Source

```xml
<!-- Outer: the same gray horizontal LinearLayout as Block 1 -->

<TextView
    android:layout_width="0dp"
    android:layout_height="wrap_content"
    android:layout_weight="1"
    android:background="#FFCDD2"
    android:text="1"
    android:textSize="24sp" />

<!-- Green: same as above, color #C8E6C9, weight 1 -->

<TextView
    android:layout_width="0dp"
    android:layout_height="wrap_content"
    android:layout_weight="2"
    android:background="#BBDEFB"
    android:text="2"
    android:textSize="24sp" />
```

---

## Part 2 · 0–10 min Block 4 — Result

```text
[    1     ][    1     ][          2          ]
   95dp        95dp              190dp
```

- The three boxes fill the gray row with no gaps. The blue box is half of the row.
- weight numbers are ratios. `1, 1, 2`, `2, 2, 4`, and `0.5, 0.5, 1` all give the same result.
- On phones with a different screen width, the 1:1:2 ratio stays the same. Fixed dp values cannot do that.
- **Try a change**: delete the blue box's `android:layout_weight="2"` line. Predict what happens when the width stays `0dp` and the weight is gone.

---

## Part 2 · 10–18 min Block 5 — Concept: The Difference Between 0dp and wrap_content

weight shares only the **leftover** space. If the starting size is `wrap_content`, the box first takes its text width, and then gets its share of the leftover space on top of that.

```text
parent 379dp, both boxes weight 1
text width: A = 16dp, AAAAAAAAAA = 157dp

wrap_content:  leftover = 379 − (16 + 157) = 206dp, 103dp more each
               A: 16 + 103 = 119dp     AAAAAAAAAA: 157 + 103 = 260dp

0dp:           leftover = 379 − 0 = 379dp, half each
               A: 190dp                AAAAAAAAAA: 190dp
```

- To split **evenly**, use `0dp`. Whatever the text length, the weight ratio becomes the width.

---

## Part 2 · 10–18 min Block 5 — Source

```xml
<!-- Row 1: inside a gray horizontal LinearLayout -->
<TextView
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:layout_weight="1"
    android:background="#FFCDD2"
    android:text="A"
    android:textSize="24sp" />

<TextView
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:layout_weight="1"
    android:background="#C8E6C9"
    android:text="AAAAAAAAAA"
    android:textSize="24sp" />

<!-- Row 2: copy row 1 and change only layout_width of both boxes to 0dp -->
```

---

## Part 2 · 10–18 min Block 5 — Result

```text
wrap_content  [A         ][AAAAAAAAAA                ]    119dp : 260dp
0dp           [A                ][AAAAAAAAAA         ]    190dp : 190dp
```

- The two rows have the same weights, but the widths are split differently. The only difference is the starting size (`wrap_content` or `0dp`).
- When you split cells evenly, as for calculator buttons or tab menus, use `0dp`.
- Android Studio shows a yellow warning (InefficientWeight) where a View has weight but its size is not `0dp`. It means the size must be measured twice, which is slower.
- **Try a change**: in row 2 (0dp), change the green box's text to 20 `A`s. Predict what happens when the text overflows a cell with a fixed width.

---

## Part 2 · 18–26 min Block 6 — Concept: Vertical weight and weightSum

- In a vertical LinearLayout, weight splits the **height**. Set the children's height to `0dp`.
- There must be some height to split. In this block, the gray column's height is set to `200dp`.
- The inner LinearLayout in the scroll frame has height `wrap_content`, so it has no leftover height. That is why you do not split the blocks by weight directly inside it.

```text
no weightSum    total = 1 + 2 = 3  -> 1/3, 2/3 (no empty space)
weightSum="6"   total = 6          -> 1/6, 2/6, 3/6 left empty
```

- `android:weightSum` goes on the parent. It sets how many parts the whole has. Without it, the whole is the sum of the children's weights.

---

## Part 2 · 18–26 min Block 6 — Source

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="200dp"
    android:layout_marginTop="8dp"
    android:background="#EEEEEE"
    android:orientation="vertical">

    <TextView
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:background="#FFCDD2"
        android:text="1"
        android:textSize="24sp" />

    <!-- Blue: layout_weight="2", color #BBDEFB, text 2 -->

</LinearLayout>
```

---

## Part 2 · 18–26 min Block 6 — Result

```text
+-----------------------------+
| 1                           |   about 67dp  (200 × 1/3)
+-----------------------------+
| 2                           |
|                             |   about 133dp (200 × 2/3)
|                             |
+-----------------------------+
```

- This is the same calculation as horizontal Block 4, applied to height. The 200dp height is split 1:2.
- **Try a change**: add `android:weightSum="6"` to the gray column. Predict the heights of the two boxes and of the empty space in dp.

---

## Part 2 · 26–34 min Block 7 — Concept: gravity Moves the Content Inside Me

```text
top|start                top|center_horizontal          top|end
center_vertical|start    center                         center_vertical|end
bottom|start             bottom|center_horizontal       bottom|end
```

- Join a horizontal position (`start`·`center_horizontal`·`end`) and a vertical position (`top`·`center_vertical`·`bottom`) with `|`. `center` centers both ways.
- If you write only one, the other uses the default (top, start).
- A TextView's `gravity` moves its **text**.
- A LinearLayout's `gravity` moves **all its child Views** together as one group.

---

## Part 2 · 26–34 min Block 7 — Source

```xml
<TextView
    android:layout_width="match_parent"
    android:layout_height="100dp"
    android:layout_marginTop="8dp"
    android:background="#EEEEEE"
    android:gravity="end|bottom"
    android:text="gravity: end|bottom"
    android:textSize="20sp" />

<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="100dp"
    android:layout_marginTop="8dp"
    android:background="#EEEEEE"
    android:gravity="center"
    android:orientation="horizontal">

    <!-- Boxes A (pink) and B (green): same as box A in Block 1 -->

</LinearLayout>
```

---

## Part 2 · 26–34 min Block 7 — Result

```text
+-----------------------------+
|                             |   TextView, gravity="end|bottom"
|         gravity: end|bottom |   -> text moves to the bottom right
+-----------------------------+
+-----------------------------+
|            [A][B]           |   LinearLayout, gravity="center"
+-----------------------------+   -> A and B centered as one group
```

- Both gray boxes have a fixed height of 100dp, so there is room to move up and down. If the height were `wrap_content`, there would be no room to move up or down.
- **Try a change**: set the `gravity` of the lower gray row (LinearLayout) to `end|bottom`

---

## Part 2 · 34–42 min Block 8 — Concept: layout_gravity Moves Me Inside My Parent

| Attribute | Who writes it | What it moves |
|---|---|---|
| `android:gravity` | The parent (or the TextView itself) | The text or all children inside me |
| `android:layout_gravity` | The child | **Just me**, inside my parent |

- `layout_gravity` works only in the direction **across** the parent's stacking direction.
- Inside a vertical LinearLayout: the stacking order already decides the up-down position, so you can set only `start`·`center_horizontal`·`end` (horizontal position).
- Inside a horizontal LinearLayout: the order already decides the left-right position, so you can set only `top`·`center_vertical`·`bottom` (vertical position).
- Each child can have its own position. The parent's `gravity` moves all children at once.

---

## Part 2 · 34–42 min Block 8 — Source

```xml
<!-- Directly in the inner vertical LinearLayout: three boxes, start, center_horizontal, end -->
<TextView
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:layout_gravity="start"
    android:layout_marginTop="8dp"
    android:background="#FFCDD2"
    android:text="start"
    android:textSize="20sp" />

<!-- Inside a gray horizontal row 100dp high: three boxes, top, center_vertical, bottom -->
<TextView
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:layout_gravity="top"
    android:background="#FFCDD2"
    android:text="top"
    android:textSize="20sp" />
```

---

## Part 2 · 34–42 min Block 8 — Result

```text
[start]                              in a vertical parent:
        [center_horizontal]          horizontal position
                              [end]
+---------------------------------+
|[top]                            |  in a horizontal parent:
|     [center_vertical]           |  vertical position
|                      [bottom]   |
+---------------------------------+
```

- The top three boxes keep their top-to-bottom stacking order. Only their horizontal positions differ.
- The bottom three boxes keep their left-to-right order. Only their vertical positions differ.
- **Try a change**: set the `start` box's `layout_gravity` to `bottom`. Predict what happens when you ask for a vertical position inside a vertical parent.

---

## Part 2 · 42–60 min Example 2 — Calculator Keypad Design

```text
Display TextView           height 120dp, gravity end|bottom,
                           padding 16dp, margin 4dp
LinearLayout (horizontal)  height 72dp   [7] [8] [9] [÷]
LinearLayout (horizontal)  height 72dp   [4] [5] [6] [×]
LinearLayout (horizontal)  height 72dp   [1] [2] [3] [−]
LinearLayout (horizontal)  height 72dp   [C] [0] [=] [+]
16 buttons: width 0dp, weight 1, height match_parent, margin 4dp
```

| Block used | Where |
|---|---|
| Blocks 4·5 | Button width `0dp` + weight 1 → four equal cells in each row |
| Block 7 | Display text to the bottom right |
| Block 3 | Display padding, margins between buttons |
| Blocks 1·2 | Four horizontal rows inside a vertical parent (the inner LinearLayout) |

---

## Part 2 · 42–60 min Example 2 — Display

```xml
<TextView
    android:layout_width="match_parent"
    android:layout_height="120dp"
    android:layout_margin="4dp"
    android:background="#EEEEEE"
    android:gravity="end|bottom"
    android:padding="16dp"
    android:text="0"
    android:textColor="#212121"
    android:textSize="48sp" />
```

- Set the height to `120dp`. Inside a scroll frame there is no leftover height, so vertical weight cannot give the display "all the remaining height" (Block 6).
- The display's 4dp margin matches the buttons' 4dp margin, so the left and right edges line up.
- `textColor` is the text color. `#212121` is almost black.

---

## Part 2 · 42–60 min Example 2 — Button Row

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="72dp"
    android:orientation="horizontal">

    <Button
        android:layout_width="0dp"
        android:layout_height="match_parent"
        android:layout_margin="4dp"
        android:layout_weight="1"
        android:text="7" />

    <!-- 8, 9, and ÷ buttons look the same -->

</LinearLayout>
```

- A button height of `match_parent` means the button uses the row's 72dp height as is.
- The button rows have a fixed height of 72dp instead of splitting height by weight. Weights nested inside weights make Android Studio show a performance warning (Nested weights).

---

## Part 2 · 42–60 min Example 2 — Complete Four Rows

| Row | Buttons |
|---|---|
| Row 1 | `7` `8` `9` `÷` |
| Row 2 | `4` `5` `6` `×` |
| Row 3 | `1` `2` `3` `−` |
| Row 4 | `C` `0` `=` `+` |

1. Copy the `7` button, paste it three times, and change the text to finish the first row. Run it to check.
2. Copy the first row from `<LinearLayout` to `</LinearLayout>`, paste it three times below, and change the text.

- Copy the symbols `÷ × −` from the walkthrough. `/`, `*`, `-` also work.
- **Try a change**: set the `7` button's `layout_weight` to `2`

---

# Part 3 — visibility, Nesting, and Profile Cards

| Part 2 review | In one line |
|---|---|
| `layout_weight` | Shares the leftover space by ratio. For equal splits, set the size to `0dp` |
| `weightSum` | The total number of parts, written on the parent. Without it, the sum of the weights |
| `gravity` | Moves the text or all children inside me |
| `layout_gravity` | Moves just me inside my parent. Only across the stacking direction |

| Time | Activity |
|---|---|
| 0–10 min | Block 9: visibility |
| 10–20 min | Block 10: LinearLayout inside LinearLayout |
| 20–45 min | Example 3: Profile card list |
| 45–55 min | Wrap-up, common mistakes |
| 55–60 min | Check and submit |

---

## Part 3 · 0–10 min Block 9 — Concept: Showing and Hiding

| `android:visibility` | Visible on screen | Takes up space |
|---|---|---|
| `visible` (default) | Yes | Yes |
| `invisible` | No | **Yes** (an empty spot remains) |
| `gone` | No | **No** (the next View moves up as if it were not there) |

- In apps, you usually change it from Kotlin code depending on the situation. For example, show `NEW` only when there is a new post, or a help message only when there is an error.
- Today you write it directly in XML and only look at how the layout changes.

---

## Part 3 · 0–10 min Block 9 — Source

```xml
<!-- Row 1: A, B, C inside a gray horizontal LinearLayout (same as box A in Block 1) -->
<TextView
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:background="#C8E6C9"
    android:visibility="invisible"
    android:text="B"
    android:textSize="24sp" />

<!-- Row 2: copy row 1 and change only B's visibility to gone -->
<TextView
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:background="#C8E6C9"
    android:visibility="gone"
    android:text="B"
    android:textSize="24sp" />
```

---

## Part 3 · 0–10 min Block 9 — Result

```text
invisible   [A]   [C]..........    B's space stays empty
gone        [A][C].............    B takes no space; C moves over
```

- In both rows, B is not visible. The difference is the **space** B takes up.
- A View that is `gone` is also left out when the weight is shared.
- **Try a change**: go back to Block 4 and add `android:visibility="gone"` to the blue box (weight 2). Predict how the two remaining boxes split the width. Undo it after you check.

---

## Part 3 · 10–20 min Block 10 — Concept: LinearLayout Inside LinearLayout

```text
gray horizontal LinearLayout
├── TextView       A (64dp × 64dp)
└── LinearLayout   vertical
    ├── TextView   Top line
    └── TextView   Bottom line

Screen:  [ A ] Top line
         [   ] Bottom line
```

- LinearLayout stacks in one direction only. To mix horizontal and vertical, **nest** LinearLayouts.
- A vertical LinearLayout inside a horizontal one: a picture on the left and two lines of text on the right. This is the basic shape of one item in a list screen.
- You can see this tree shape in the **Component Tree** of the Design view.

---

## Part 3 · 10–20 min Block 10 — Source

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_marginTop="8dp"
    android:background="#EEEEEE"
    android:orientation="horizontal">

    <!-- Box A: layout_width="64dp", layout_height="64dp", pink -->

    <LinearLayout
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:orientation="vertical">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Top line"
            android:textSize="20sp" />

        <!-- Bottom line TextView: same as above -->

    </LinearLayout>

</LinearLayout>
```

---

## Part 3 · 10–20 min Block 10 — Result and Nesting Rules

- Two lines of text sit one above the other, to the right of pink A. The outside is horizontal, and the inside is vertical.
- There are two closing tags `</LinearLayout>`. Close the inner one first. Matching indentation makes the pairs easier to find.
- Nest only as many levels as you really need. The deeper the nesting, the longer it takes to draw the screen.
- Weights nested inside weights make Android Studio show a performance warning (Nested weights).
- **Try a change**: set the `orientation` of the inner vertical LinearLayout to `horizontal`

---

## Part 3 · 20–45 min Example 3 — Profile Card Design

```text
+----------------------------------+   card: horizontal LinearLayout
| +----+  Hong Gildong      [NEW]  |   padding 12dp, marginTop 8dp
| | H  |  Have a great day         |
| +----+                           |
+----------------------------------+
  ^       ^                   ^
  |       |                   +-- badge: wrap_content,
  |       |                       layout_gravity center_vertical
  |       +-- text area: vertical LinearLayout, width 0dp + weight 1,
  |           layout_gravity center_vertical, layout_marginStart 12dp
  +-- photo spot: 56dp × 56dp, gravity center
```

---

## Part 3 · 20–45 min Example 3 — Blocks Used

| Part | Attributes | Block |
|---|---|---|
| Card | Horizontal LinearLayout, padding 12dp, marginTop 8dp | 1, 3 |
| Photo spot | Fixed at 56dp × 56dp, `gravity="center"` to center the text | 1, 7 |
| Text area | Width `0dp` + weight 1 → all the width left after the photo and badge | 4, 5 |
| Text area | `layout_gravity="center_vertical"` → vertically centered in the card | 8 |
| Text area | `layout_marginStart="12dp"` → a gap between it and the photo | 3 |
| Inside the text area | Name and status text in a vertical LinearLayout | 10 |
| Badge | `layout_gravity="center_vertical"`, `gone` on the second card | 8, 9 |

---

## Part 3 · 20–45 min Example 3 — Source ① Card and Photo Spot

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_marginTop="8dp"
    android:background="#EEEEEE"
    android:orientation="horizontal"
    android:padding="12dp">

    <TextView
        android:layout_width="56dp"
        android:layout_height="56dp"
        android:background="#BBDEFB"
        android:gravity="center"
        android:text="H"
        android:textSize="24sp" />

    <!-- The text area and badge continue on the next slide -->
```

---

## Part 3 · 20–45 min Example 3 — Source ② Text Area and Badge

```xml
    <LinearLayout
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:layout_gravity="center_vertical"
        android:layout_marginStart="12dp"
        android:layout_weight="1"
        android:orientation="vertical">

        <!-- Name: 18sp, bold / status text: 14sp -->

    </LinearLayout>

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_gravity="center_vertical"
        android:background="#FFCDD2"
        android:padding="4dp"
        android:text="NEW"
        android:textSize="12sp" />

</LinearLayout>
```

---

## Part 3 · 20–45 min Example 3 — Three Cards

After you finish the first card and run it, copy the card from `<LinearLayout` to `</LinearLayout>`, paste it twice, and change it as in the table below.

| Card | Photo text | Name | Status text | Badge |
|---|---|---|---|---|
| 1 | `H` | `Hong Gildong` | `Have a great day` | Visible |
| 2 | `K` | `Kim Cheolsu` | `In a meeting` | `android:visibility="gone"` |
| 3 | `L` | `Lee Younghee` | `On vacation until the weekend. Please email me for anything urgent.` | Visible |

- The long status text on the third card wraps onto two lines inside the text area. Because weight sets the width of the text area, the text does not push the badge out.
- On the second card the badge is `gone`, so its space disappears too, and the text area gets wider by that much.

---

## Part 3 · 20–45 min Example 3 — Result

```text
+----------------------------------------------------+
| [H]  Hong Gildong                            [NEW] |
|      Have a great day                              |
+----------------------------------------------------+
| [K]  Kim Cheolsu                                   |
|      In a meeting                                  |
+----------------------------------------------------+
| [L]  Lee Younghee                            [NEW] |
|      On vacation until the weekend. Please         |
|      email me for anything urgent.                 |
+----------------------------------------------------+
```

- **Try a change**: in the first card's text area, set `layout_width` to `wrap_content` and delete the `layout_weight` line. Predict where the badge goes.

---

## Part 3 · 45–55 min — Wrap-up: All Attributes on One Slide

| Attribute | What it does | Block |
|---|---|---|
| `orientation` | Stacks children horizontally or vertically, in the order you add them | 1, 2 |
| `layout_width` · `layout_height` | `wrap_content` fits the content, `dp` is fixed, `match_parent` is as big as the parent, `0dp` lets weight decide | 1, 2, 4 |
| `padding` · `layout_margin` | Inside the border (painted) · outside | 3 |
| `layout_weight` | Shares the leftover space by ratio | 4, 5, 6 |
| `weightSum` | The parent's total number of parts | 6 |
| `gravity` | Position of the text or all children inside me | 7 |
| `layout_gravity` | My position inside my parent, only across the stacking direction | 8 |
| `visibility` | `visible` · `invisible` (space kept) · `gone` (no space) | 9 |

---

## Part 3 · 45–55 min — Common Mistakes

| Symptom | Cause |
|---|---|
| A View does not show on screen | You set the size to `0dp` and forgot the weight. Or the 0dp direction is not the stacking direction |
| Cells do not split evenly | You gave weight, but the size is `wrap_content`, not `0dp` |
| `layout_gravity` has no effect | You asked for the same direction the parent stacks in |
| Vertical weight has no effect | The parent's height is `wrap_content`, so there is no height to split |
| Outer frame padding has no effect | The template code resets the padding of the outer frame (`@+id/main`) |
| The app closes as soon as it starts | You put two or more children in `ScrollView` |
| `Unresolved reference` build error | You deleted the outer frame's `android:id="@+id/main"` |

---

## Part 3 · 55–60 min — Check and Submit

- [ ] The 10 blocks and 3 examples appear in order with their titles, and you can scroll the screen up and down.
- [ ] You can type into the input fields of Example 1, and the password shows as dots.
- [ ] The 16 buttons of Example 2 sit in four rows, and the four buttons in each row have equal width.
- [ ] Of the three cards in Example 3, only the second card has no badge.
- [ ] You wrote both the prediction and the actual result for all 13 rows of the Try a change table.

Submit: three screenshots showing Examples 1, 2, and 3, and `activity_main.xml`

---

## Try More

If you finish early, do the Try More section of the lab sheet.

1. Add `android:backgroundTint="#FF9800"` to the operator buttons `÷ × − + =` in Example 2 to change their color
2. Change the last row of Example 2 to three buttons `0` `.` `=` and make `0` two cells wide
3. Add a fourth card to Example 3, and set its status text to `gone` so only the name shows
4. Put a `|` character between the links in Example 1's link row, and move the whole link row to the center of the box (hint: Block 8)
5. Rotate the emulator to landscape and describe in one sentence how the blocks and examples change
