---
description: Generate student feedback using the student-feedback prompt template.
---

Create a sub-agent feedback-mentor and assign it the following task:
task_start
1. Write a feedback for $ARGUMENTS.
2. Save the result to relative path "./feedbacks/output/фамилия_имя_отчество-YYYY-MM-DD.json" using `write` tool. Path "./feedbacks/output/" already exists.
3. Verify the created JSON file using `read` tool and, if corrections are needed, use `edit` tool.
4. Run the batch script using a relative path ./json_to_docx.bat "./путь_к_созданному_json_файлу" using `bash` tool.
5. If the task is completed successfully, report [SUCCESS]: followed by a brief description of what was done. Otherwise, report [ERROR]: with detailed information about the error.
task_end
