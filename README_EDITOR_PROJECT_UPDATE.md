# CUT & RIGHT - Editor / Project Separation

## What's changed
- Editor profiles are stored in the `Editor` model only.
- Project content is stored independently in the new `Project` model.
- Each project is linked to an editor through `Project.editor`.
- `/editors/` displays editor profiles.
- `/projects/` displays project cards, likes and comments.
- `/add-editor/` adds an editor profile.
- `/add-project/` adds a project and lets you choose its editor.
- The existing Aqua Splash theme is retained.
- Existing editor project image/video/description data is copied into a `Previous Project` record by migration `0003_separate_projects`.
- Existing likes and comments are linked to that migrated project where possible.

## Apply the update
1. Make a backup of your current project folder and database first.
2. Copy the updated files into your project.
3. Activate your Python virtual environment.
4. Run:

   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

No `makemigrations` command is needed because the migration file is included.

## Main URLs
- `/` - Home
- `/editors/` - Editors
- `/projects/` - Projects
- `/add-editor/` - Add editor
- `/add-project/` - Add project
- `/admin/` - Django admin

## Admin
You can add and manage Editors and Projects separately from Django admin.

## Important
The project database is included in this archive as it was in the uploaded ZIP. Keep a backup before applying migrations to any production database. Your uploaded `settings.py` contains hard-coded Cloudinary credentials; rotate the Cloudinary API secret and move credentials into environment variables before deploying publicly.
