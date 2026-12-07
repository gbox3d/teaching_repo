[Week 15 overview](README.md) · [한국어](question_bank_W.md)

# Essay Question Bank W — Weeks 1–7 and the LinearLayout Workshop

This bank has 13 essay questions covering weeks 1–7 and the [LinearLayout UI workshop](../../specials/ui_linear_layout/README.md). Exam questions are taken from this bank. The number of questions, the time, and how to submit are announced separately. Week 8 was the midterm week, so it has no questions. Answer all of ①, ②, and ③ for each question. Each item is worth 5 points, so each question is worth 15 points. Model answers and grading criteria are not published.

## How to Write Your Answer

- The exam is open book, and you may use AI tools. You may not talk with other people or exchange screens or files with them.
- Write in your own words. Your score depends less on knowing the right term and more on how well you explain why it works that way.
- For ③, write your own example or change the names and values in a class example. Write only the key lines of code (5–20 lines) and explain what each line or block does. Point out which part of the example matches your explanation in ① and ②.

## W01. val and var, String Templates (Week 1)

**Question.** Explain Kotlin's `val` and `var`, and explain them with an example you write. Write the following.  
① The difference between `val` and `var`, and what kind of value each is used for  
② What `$variableName` does inside a string  
③ Example: a `main` function that stores a student ID, name, and score in variables and prints them together with "Pass" if the score is 60 or more and "Fail" otherwise, and what each line does  

## W02. The Screen File and the Code File (Week 2)

**Question.** Explain the two files that make an Android app screen, `activity_main.xml` and `MainActivity.kt`, and explain them with an example you write. Write the following.  
① What each file is responsible for, and the code that connects the two  
② How `android:id` in XML connects to `findViewById` in Kotlin  
③ Example: the XML (TextView, Button) and Kotlin code for a counter that goes up by 1 each time you press a button, and the order of what happens when you press it  

## W03. Activity Lifecycle and Screen Rotation (Week 3)

**Question.** Explain the Activity lifecycle, and explain an example you write that keeps a number when the screen rotates. Write the following.  
① The lifecycle callbacks called, in order, when you launch the app and when you press the Home button  
② Why the counter goes back to 0 when you rotate the screen  
③ Example: code that saves the number in `onSaveInstanceState` and restores it in `onCreate`, and what each line does  

## W04. Opening a Second Screen with an Intent (Week 4)

**Question.** Explain how to open another screen with an Intent, and explain it with an example you write. Write the following.  
① What an explicit Intent is and what `startActivity` does  
② How to pass a value with `putExtra` and `getStringExtra`  
③ Example: code that shows the name typed on the first screen as "Hello, (name)" on a second screen and returns with a [Back] button, with an explanation  

## W05. Fragment (Week 4)

**Question.** Explain what a Fragment is, and explain it with a suitable example you write. Write the following.  
① What a Fragment is and how it relates to an Activity  
② One example of a screen where Fragments are useful, and why  
③ Example: the layout (a drawing or XML) and code of a screen where buttons switch between two Fragments inside one Activity, with an explanation of how it works  

## W06. The Main Thread and ANR (Week 5)

**Question.** Explain the main thread and ANR, and explain an example you write that does not freeze the screen. Write the following.  
① What the main thread does  
② What happens if you wait 5 seconds with `Thread.sleep(5000)` inside a button listener, and why  
③ Example: code that hands a 5-second job to another thread and shows "Search complete" on the screen when it finishes, with an explanation  

## W07. Coroutines and delay (Week 6)

**Question.** Explain coroutines, and explain a countdown example you write. Write the following.  
① What `lifecycleScope.launch { }` and `delay(1000)` do  
② The difference between `delay` and `Thread.sleep`  
③ Example: code for a countdown that shows 5 down to 1, changing every second, and a [Stop] button, with an explanation  

## W08. ViewModel (Week 7)

**Question.** Explain ViewModel, and explain an example you write that keeps a value when the screen rotates. Write the following.  
① Why values stored in the Activity and coroutines in `lifecycleScope` disappear when the screen rotates  
② Why a ViewModel survives screen rotation, and why you get it with `by viewModels()`  
③ Example: code that keeps a counter (or a countdown) in a ViewModel so it continues after rotation, with an explanation  

## W09. Direction and Size in LinearLayout (LinearLayout Workshop Blocks 1 and 2)

**Question.** Explain how LinearLayout stacks Views and how sizes are set, and explain it with an example you write. Write the following.  
① The `orientation` values `horizontal` and `vertical`  
② The difference between `wrap_content`, `match_parent`, and a fixed `dp` size, and why text size uses `sp`  
③ Example: the XML for a screen with one title line at the top and three buttons in a row below it, and why you chose each size attribute  

## W10. padding and margin (LinearLayout Workshop Block 3, Example 1)

**Question.** Explain padding and margin, and explain a login screen example you write. Write the following.  
① The difference between `padding` and `layout_margin` (which side of the border becomes empty, and whether the background color fills it)  
② Attributes that set only one side (`paddingStart`, `layout_marginTop`, and so on), and why `Start` and `End` are used instead of left and right  
③ Example: XML for a login screen with a title, two input fields, and a button, with space inside the box and between the fields, and an explanation  

## W11. layout_weight and 0dp (LinearLayout Workshop Blocks 4–6, Example 2)

**Question.** Explain `layout_weight`, and explain a calculator keypad example you write. Write the following.  
① What `layout_weight` divides and how it divides it  
② Why the size in the stacking direction is set to `0dp` (how it differs from `wrap_content`)  
③ Example: XML for one row of a calculator keypad (four buttons of equal width), and how to make just one of the buttons twice as wide  

## W12. gravity and layout_gravity (LinearLayout Workshop Blocks 7 and 8)

**Question.** Explain the difference between `gravity` and `layout_gravity`, and explain it with an example you write. Write the following.  
① What `gravity` and `layout_gravity` each move, and whose  
② Inside a vertical LinearLayout, the directions a child can and cannot move with `layout_gravity`, and why  
③ Example: XML that puts a centered title and a button at the right end inside a vertical LinearLayout, with an explanation  

## W13. visibility and Nested LinearLayouts (LinearLayout Workshop Blocks 9 and 10, Example 3)

**Question.** Explain `visibility` and how to nest LinearLayouts, and explain a profile card example you write. Write the following.  
① The difference between `visible`, `invisible`, and `gone`  
② Why you put a LinearLayout inside a LinearLayout  
③ Example: the XML structure of one profile card (a photo spot on the left, two lines for name and status in the middle, a badge on the right), and whether you would use `invisible` or `gone` to hide the badge, and why  
