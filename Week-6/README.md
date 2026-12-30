# Week 6 - Lists, Dictionaries, and capstone project

## Summary

The syllabus requires that I create a capstone project to demonstrate my knowledge of lists, dictionaries, etc, but I wanted an individual project for each thing before ending in the capstone, so I added some projects of my own.

## To-Do program (lists)

This is to demonstrate my knowledge of lists. It will be a menu-driven program that keeps a to-do list in memory

- Menu options: add a task, show all tasks numbered from 1, remove a task by a number, move a task up or down, clear completed tasks, quit.

- Mark tasks done by keeping a second list of completed tasks

- Reject invalid task numbers with a message instead of crashing

- Stretch: insert a task at a chosen position; undo the last removal.

This demonstrates: append, insert, pop, remove, index, in, len, indexing, swapping items, looping with enumerate.

## Grade statistics calculator (lists of numbers)

User enters test scores until they type done; the program reports on them.

- Report count, total average, highest and lowest score

- Calculate the median by sorting a copy of the list (the original order stays untouched)

- Show the top 3 and bottom 3 scores using slicing

- List every score above the average, and count how many scores fall in each letter grade(A-F)

- Stretch: remove the lowest score before averaging; write sum, max, min myself with loops, then compare with the built-ins

This demonstrates: sorted vs .sort(), slicing, sum/min/max, list copying, accumulating results in a loop, filtering into a new list.

## Contact book (dictionaries)

This is a program that stores contacts as name, phone number pairs.

- Add, lookup, update and delete a contact by name

- Show all contacts in alphabetical order

- Looking up a missing name gives a friendly message (use in or .get(), never a crash)

- Search for every contact whose name contains some typed letters (no idea what this means)

- Stretch: make names case-insensitive; warn before overwriting an existing contact


This demonstrates: creating dicts, adding/updating/deleting keys, in, .get(), .keys(), .values(), .items(), del, .pop(), looping over a dict
