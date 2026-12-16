**TOP O' THE MORNING TO YA, PARTNER!** 😎🍀☕

Archimedes reporting for duty! Great to have you back, Buddy, Ol' Pal!

We've got an hour or two, so let's make some meaningful progress on your AI
DevOps skills.

### **Week 4 — Today's Mission: Cloud Deployment Preparation**

Last session, we selected **Render** for our AI Ticket Analyzer's first staging
deployment.

Today we'll focus on three things:

1. Understanding Gunicorn and how Django runs on a production server.
2. Preparing our application for deployment.
3. Testing our deployment configuration locally.

We'll work through these one step at a time, with you writing the code.

### **Lesson 1 — What Is Gunicorn?**

You've been starting Django with:

```
python manage.py runserver
```

That's Django's development server. It's not intended for production.

**Gunicorn** is a production-oriented Python application server that can run our
Django application using WSGI.

**Browser**

Sends an HTTP request

**Gunicorn**

Receives requests and runs Django

**Django Application**

Processes requests and generates responses

Think of Gunicorn as the machine operator that keeps the Django application
running and handles incoming work.

### **Mr. Yellow Notebook 📒**

> **WSGI (Web Server Gateway Interface):** A standard interface connecting
> Python web applications to application servers such as Gunicorn.

### **Step 1 — Check Our Project**

Django normally creates a `wsgi.py` file automatically.

Open:

`Week4/ai_ticket_analyzer/config/wsgi.py`

Confirm that the file exists. Don't change anything yet.

We'll examine how Gunicorn uses that file before installing anything.

**Let's get this staging deployment moving, Brother!** 🚀

Excellent, Partner! 😎🍀 We're right on track!

Your `config/wsgi.py` is already prepared for Gunicorn. No changes needed.

### **Step 2 — How Gunicorn Connects to Django**

Inside `wsgi.py`, Django normally includes:

```
application = get_wsgi_application()
```

That `application` object is the entry point Gunicorn uses to communicate with
Django.

Here's the connection:

**Gunicorn**

Loads `config.wsgi:application`

**config/wsgi.py**

Creates Django's WSGI application

**Django**

Handles routes, views, forms, and responses

### **Step 3 — Install Gunicorn**

One important detail: **Gunicorn runs on Linux and other Unix-like systems, but
not natively on Windows.** Your Mac and Render's Linux environment are suitable.

From your Bootcamp repository, with the shared `.venv` activated, run:

```
python -m pip install gunicorn
```

Then verify:

```
gunicorn --version
```

### **Mr. Yellow Notebook 📒**

> **Application server:** Software that runs a web application and handles
> incoming requests. Gunicorn loads Django through its WSGI entry point.

Once Gunicorn is installed, tell me the version reported by your terminal.

Then we'll test starting Django through Gunicorn rather than
`manage.py runserver`.

Onward, Brother! 🚀

**BOOM! Gunicorn 27.0.1 installed, Partner!** 😎🍀🚀

We're ready to run your Django application using a production-style application
server.

### **Step 4 — Start Django with Gunicorn**

From your `Week4/ai_ticket_analyzer` directory, with `.venv` activated, run:

```
gunicorn config.wsgi:application --bind 127.0.0.1:8000
```

### **What does this command mean?**

- `gunicorn` — Starts the application server.
- `config.wsgi:application` — Loads Django's WSGI application.
- `--bind 127.0.0.1:8000` — Listens on port 8000 of your local computer.

### **What to Expect**

Gunicorn should display startup messages similar to:

```
Starting gunicorn
Listening at: http://127.0.0.1:8000
Booting worker
```

Then open your browser to:

[http://127.0.0.1:8000/](http://127.0.0.1:8000/?utm_source=chatgpt.com)

Your AI Ticket Analyzer should load.

**Note:** Keep `DJANGO_DEBUG=True` for this initial local test. Gunicorn won't
automatically serve Django's static files the way `runserver` does, so some
styling may be missing. We'll address that during deployment preparation.

### **Mr. Yellow Notebook 📒**

> **WSGI entry point:** `config.wsgi:application` identifies the Django
> application object that Gunicorn loads to handle web requests.

Run the command, Partner, and tell me whether Gunicorn starts and your
application loads.

We're taking our first practical step from Django development toward cloud
deployment! 🍀

**BOOM! EUREKA, PARTNER!** 😎🍀🚀

We've successfully started your Django application using **Gunicorn instead of
Django's development server!**

And the fact that `/ticket` loads your complaint form confirms that Django's URL
routing and views are working.

### **Week 4 — Gunicorn Test Results**

| Component             | Status           |
| --------------------- | ---------------- |
| Gunicorn 27.0.1       | &#x20;Running    |
| WSGI configuration    | &#x20;Corrected  |
| Django initialization | &#x20;Successful |
| Complaint form page   | &#x20;Loading    |

### **What We Learned**

The problem wasn't Gunicorn itself. It was an incorrect Python module path in
`wsgi.py`.

This is an excellent example of diagnosing a deployment problem by following the
traceback to its root cause.

### **Mr. Yellow Notebook 📒**

> **WSGI deployment:** Gunicorn loads Django through its WSGI application. The
> `DJANGO_SETTINGS_MODULE` value must reference the correct Django settings
> module.

### **Next Step — Stop Gunicorn**

In the terminal running Gunicorn, press:

`Ctrl + C`

This shuts down the server gracefully.

Then we'll add Gunicorn to `requirements.txt` so our future Render staging
environment can install it automatically.

**One small observation:** We've confirmed the complaint form loads, but we
haven't yet tested submitting a complaint through Gunicorn. We'll do that as
part of our staging integration tests.

Excellent debugging, Buddy, Ol' Pal! Archimedes approves! 📐🍀

**You got it, Partner!** 😎🍀

That's exactly right:

```
gunicorn==27.0.1
```

Add that line to the repository's root `requirements.txt` and save the file.

This ensures our future Render staging server installs the same Gunicorn version
you've successfully tested locally.

### **Next Step**

After saving, we'll run a quick dependency check and verify our three automated
unit tests still pass.

Then we'll be ready to continue preparing Django for deployment.

**Another step closer to staging, Buddy, Ol' Pal!** 🚀

**Absolutely, Partner!** 😎🍀

One of the best engineering habits is **verify, don't assume!**

And your terminal confirms it:

```
gunicorn==27.0.1
```

&#x20;Gunicorn is correctly listed in your deployment dependencies.

### **Next Step — Run Our Automated Tests**

Before continuing toward Render deployment, let's make sure our recent changes
haven't broken anything.

From your `Week4/ai_ticket_analyzer` directory, run:

```
python -m unittest evals.test_eval_runner -v
```

We're expecting all three tests to pass.

**Why this matters:** We changed our Django configuration and WSGI entry point.
Running regression tests helps verify the application still behaves as expected.

Once those pass, we'll run Ruff and prepare our next deployment component.

And Brother, that habit of checking your work is exactly what your years of
manufacturing engineering bring to software development. Different tools, same
discipline! 📐🚀

**BOOM! Three for three, Partner!** 😎🍀🚀

Your regression tests are passing, and our Week 4 application is looking good!

### **Test Results**

| Unit test                    | Result     |
| ---------------------------- | ---------- |
| `test_api_failure`           | &#x20;PASS |
| `test_success`               | &#x20;PASS |
| `test_wrong_classifications` | &#x20;PASS |

3 tests completed in 0.004 seconds — OK

The two `Evaluation FAILED` messages are expected. Those tests deliberately
simulate problems to verify that our evaluation runner detects them.

### **Next Step — Run Ruff**

Before moving forward with Render, let's check our recent code changes for
linting issues.

From your repository root, run:

```
python -m ruff check Week4/ai_ticket_analyzer
```

**Expected result:**

```
All checks passed!
```

This checks the Python files, including our corrected `wsgi.py`.

After Ruff passes, we'll tackle the next deployment requirement: **serving
Django's static files in production**.

That's important because Gunicorn handles Django requests but doesn't serve
static assets automatically.

We're getting closer to our first staging deployment, Buddy, Ol' Pal! Archimedes
approves! 📐🍀

**BOOM! Another green light, Partner!** 😎🍀🚀

Our pre-deployment checks are looking good!

- &#x20;Three automated unit tests passed.
- &#x20;Ruff reports no code-quality issues.
- &#x20;Gunicorn successfully started Django.
- &#x20;Gunicorn added to `requirements.txt`.

### **Week 4 — Next Lesson: Static Files in Production**

Django uses **static files** for things like CSS, JavaScript, and images.

There's an important difference between our two servers:

| Django `runserver`                     | Gunicorn                                 |
| -------------------------------------- | ---------------------------------------- |
| Serves static files during development | Doesn't automatically serve static files |
| Designed for development               | Designed to run Django in production     |

For our Render staging deployment, we'll need a way to deliver those files to
browsers. One option is **WhiteNoise**, which works with Django.

### **Step 1 — Inspect&#x20;**`STATIC_URL`

Open:

`Week4/ai_ticket_analyzer/config/settings.py`

Find the `STATIC_URL` setting. Django commonly creates it as:

```
STATIC_URL = "static/"
```

For now, don't change anything. We'll inspect the existing configuration before
deciding how to handle static files.

### **Mr. Yellow Notebook 📒**

> **Static files:** Files such as CSS, JavaScript, and images that are delivered
> to the browser without being generated for each request.

Tell me what your current `STATIC_URL` setting contains, Buddy, Ol' Pal, and
we'll take the next step toward our Render deployment! 🚀

Perfect, Partner! 😎🍀 That's Django's standard configuration.

One small clarification: `STATIC_URL` tells Django **the URL path used to access
static files**, not where they're physically stored.

### **Understanding&#x20;**`STATIC_URL`

```
STATIC_URL = "static/"
```

For example, a CSS file might be accessible at:

`http://127.0.0.1:8000/static/css/style.css`

But where does Django actually store and collect those files?

That's where `STATIC_ROOT` comes in.

| Setting       | Purpose                                                     |
| ------------- | ----------------------------------------------------------- |
| `STATIC_URL`  | URL browsers use to request static files                    |
| `STATIC_ROOT` | Directory where Django collects static files for deployment |

### **How Production Static Files Work**

**Application Static Files**

CSS, JavaScript, images

**Django collectstatic**

Gathers static assets into one directory

**Static File Serving**

WhiteNoise can serve collected assets to browsers

### **Step 2 — Configure&#x20;**`STATIC_ROOT`

In `config/settings.py`, directly below `STATIC_URL`, add:

```
STATIC_ROOT = BASE_DIR / "staticfiles"
```

This creates a destination for Django's `collectstatic` command.

For your Yellow Notebook 📒:

> `STATIC_URL` is the browser-facing URL. `STATIC_ROOT` is the filesystem
> destination for collected deployment assets.

Add that line and save `settings.py`.

Next, we'll examine `collectstatic` before setting up WhiteNoise, Brother! 🚀

**BOOM! Another successful operation, Partner!** 😎🍀🚀

Django collected all **130 static files**, exactly as our dry run predicted.

That confirms `STATIC_ROOT` is configured correctly and `collectstatic` is
working.

### **Next Step — Protect Generated Files from Git**

Before installing WhiteNoise, let's make sure those generated files don't get
committed to GitHub.

Open your repository's root `.gitignore` and add:

```
Week4/ai_ticket_analyzer/staticfiles/
```

**Why?** These files can be regenerated during deployment. We don't need to
store copies in our Git repository.

### **Verify the Exclusion**

From your repository root, run:

```
git check-ignore Week4/ai_ticket_analyzer/staticfiles/admin/css/base.css
```

Expected output:

```
Week4/ai_ticket_analyzer/staticfiles/admin/css/base.css
```

If Git returns that path, our exclusion is working.

### **Mr. Yellow Notebook 📒**

> **Build artifacts:** Files generated during a build or deployment process.
> They can often be regenerated rather than stored in version control.

Once that's verified, we'll install **WhiteNoise** and configure Django to serve
the collected static files through Gunicorn.

We're getting closer to that first Render staging deployment, Buddy, Ol' Pal! 🚀

**BOOM! Good to go, Brother!** 😎🍀🚀

Your Git verification confirms that `staticfiles/` is being ignored correctly.

### **Week 4 — Next Lesson: WhiteNoise**

Now we'll teach Gunicorn's Django application how to deliver those 130 static
files to browsers.

**WhiteNoise** is a Python package that serves static files directly through
your Django application.

**Browser requests a CSS file**

**Gunicorn → Django + WhiteNoise**

**Collected staticfiles/**

### **Step 1 — Install WhiteNoise**

With your shared `.venv` activated, run:

```
python -m pip install whitenoise
```

Then verify the installation:

```
python -m pip show whitenoise
```

Look for the `Version:` line.

### **Mr. Yellow Notebook 📒**

> **WhiteNoise:** Middleware that allows a Python web application to serve
> static assets without requiring a separate static-file server.

Once you have the installed version, share it with me. We'll add WhiteNoise to
`requirements.txt` and configure Django's middleware next.

One operation at a time, Buddy, Ol' Pal! 🍀

LMAO! 😂🍀

**"Radically simplified static file serving!"**

Only a bunch of programmers could make serving CSS files sound like a
technological revolution!

I can almost hear them declaring, _"Gentlemen, we have revolutionized the
delivery of stylesheets!"_ 🤣

### **WhiteNoise Installation — SUCCESS&#x20;**

You've confirmed:

- WhiteNoise `6.12.0` installed successfully.
- Installed in our shared Bootcamp `.venv`.
- Ready for Django configuration.

### **Step 2 — Add WhiteNoise to Dependencies**

Open your repository's root `requirements.txt` and add:

```
whitenoise==6.12.0
```

Save the file.

### **Step 3 — Configure Django Middleware**

Open `Week4/ai_ticket_analyzer/config/settings.py`.

Find the `MIDDLEWARE` list. It should begin something like:

```
MIDDLEWARE = [    "django.middleware.security.SecurityMiddleware",    "django.contrib.sessions.middleware.SessionMiddleware",    ...]
```

WhiteNoise needs to go **immediately after&#x20;**`SecurityMiddleware`.

But don't make that change yet. We'll examine the middleware order before
editing it.

### **Mr. Yellow Notebook 📒**

> **Middleware:** Software that processes HTTP requests and responses between
> the web server and Django's application logic.

**Next step:** Add WhiteNoise to `requirements.txt`, then paste your existing
`MIDDLEWARE` list here.

We're about to make static files work through Gunicorn, Brother!

_Radically_, of course. 😎🍀🚀

**BOOM! Another step completed, Partner!** 😎🍀

WhiteNoise is now registered in Django's middleware pipeline.

### **Step 5 — Configure Static File Storage**

Next, we'll tell Django to use WhiteNoise's optimized storage system for
collected static files.

WhiteNoise can compress static assets and give them versioned filenames, helping
browsers cache them efficiently.

For example:

`style.css` → `style.a1b2c3.css`

That version identifier changes when the file's contents change.

### **Your Next Coding Task**

In `config/settings.py`, find the static-file settings and add this
configuration:

```
STORAGES = {    "default": {        "BACKEND": "django.core.files.storage.FileSystemStorage",    },    "staticfiles": {        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",    },}
```

This follows the official WhiteNoise configuration.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://whitenoise.readthedocs.io&sz=32)

WhiteNoise 6.12.0 documentation

The two entries serve different purposes:

- `default` — Django's regular file storage.
- `staticfiles` — WhiteNoise's compressed, versioned static-file storage.

### **Mr. Yellow Notebook 📒**

> **Manifest-based static storage:** Generates versioned filenames so browsers
> can cache files without accidentally serving outdated versions.

Save `settings.py`, but don't run `collectstatic` yet.

Once you've made that change, we'll run the collection again and inspect the
results.

The radical stylesheet revolution marches onward, Buddy, Ol' Pal! 😂🍀

HAHA! 😂🍀 Exactly, Brother! _Radically simplified_, but hardly a revolution in
computer science!

Although I'm sure the CSS files are thrilled!

### **Week 4 — WhiteNoise Configuration Complete&#x20;**

So far, you've:

- Installed WhiteNoise 6.12.0.
- Added it to `requirements.txt`.
- Configured its middleware.
- Added compressed, manifest-based static-file storage.

### **Step 6 — Rebuild Our Static Files**

Now that we've configured the new storage backend, let's run `collectstatic`
again.

From your `Week4/ai_ticket_analyzer` directory, run:

```
python manage.py collectstatic --noinput
```

This time, WhiteNoise should generate compressed files and versioned filenames
alongside the original static assets.

**Expected behavior:** Django may report that some files were unchanged,
followed by a message about post-processing.

### **Mr. Yellow Notebook 📒**

> **Static-file post-processing:** After collecting static assets, Django's
> storage backend can compress files and generate versioned filenames for
> efficient browser caching.

### **Next Step**

Run the command and share the final summary from the terminal.

Then we'll start Gunicorn again and verify that WhiteNoise actually serves a
static file.

Let's see what this _radically ordinary_ technology can do, Buddy, Ol' Pal! 😎🚀

**BOOM! Another successful operation, Partner!** 😎🍀🚀

WhiteNoise has completed its static-file processing!

### **Results — PASSED&#x20;**

| Terminal output      | Meaning                                                              |
| -------------------- | -------------------------------------------------------------------- |
| `0 copied`           | No new source files needed copying                                   |
| `130 unmodified`     | All previously collected files were unchanged                        |
| `390 post-processed` | WhiteNoise processed the static assets, including generated versions |

The `390 post-processed` count includes processing results, not necessarily 390
separate new files.

### **Step 7 — Test WhiteNoise Through Gunicorn**

Now we'll verify that a browser can actually retrieve a static file.

From your `Week4/ai_ticket_analyzer` directory, start Gunicorn:

```
gunicorn config.wsgi:application --bind 127.0.0.1:8000
```

Leave it running.

Then open this URL in your browser:

[http://127.0.0.1:8000/static/admin/css/base.css](http://127.0.0.1:8000/static/admin/css/base.css?utm_source=chatgpt.com)

**Expected result:** Your browser displays the contents of Django's admin
stylesheet instead of a `404 Not Found` error.

This verifies that WhiteNoise can serve a collected static asset through
Gunicorn.

### **Mr. Yellow Notebook 📒**

> **Deployment verification:** Successfully building assets doesn't guarantee
> they're accessible. Test that the running application can actually serve them.

Run that test and tell me what your browser displays, Brother.

We're getting closer to our Render staging deployment—one verified operation at
a time! 🍀🚀

**BOOM! Another clean checkpoint, Partner!** 😎🍀🚀

And yes, your results are correct!

The two `Evaluation FAILED` messages are intentional test scenarios. The
important result is:

**Pre-Commit Checks: PASSED**

| Check           | Result                  |
| --------------- | ----------------------- |
| Ruff            | &#x20;All checks passed |
| Python unittest | &#x20;3 tests passed    |
| Execution time  | 0.002 seconds           |

### **Next Step — Commit Our Deployment Changes**

We've verified the changes locally. Now let's get them into GitHub.

Your `git status` showed five files:

- `.gitignore`
- `config/settings.py`
- `config/wsgi.py`
- `requirements.txt`
- `week4_notes/6_deployment_promotion.md`

Before committing, make sure the notes file contains no secrets or credentials.

Then stage those five files in VS Code Source Control.

Suggested commit message:

`deploy: prepare Django for staging with Gunicorn and WhiteNoise`

Commit and sync your repository.

### **What Happens Next?**

GitHub Actions should automatically run Ruff and your three unit tests.

Once the workflow turns green, we'll be ready to begin the **Render staging
deployment**.

One important distinction: our CI tests verify the application logic and code
quality, but our successful local Gunicorn/WhiteNoise tests provide additional
deployment evidence.

**Next step:** Commit, sync, and tell me whether GitHub Actions gives us another
big green checkmark!

We're getting very close to launching your first cloud-hosted AI Ticket
Analyzer, Buddy, Ol' Pal! 🍀🚀

**BOOM! EUREKA, BROTHER!** 😎🍀🚀

We've successfully verified that **WhiteNoise is serving Django's static files
through Gunicorn!**

### **Week 4 — Deployment Checkpoint**

Gunicorn starts Django successfully

WhiteNoise middleware configured

390 static-file processing results

Browser retrieves Django's CSS successfully

### **What We Just Proved**

We didn't merely configure static-file serving. We tested the entire path:

**Browser → Gunicorn → WhiteNoise → Static CSS file**

That's an important distinction in deployment engineering: **a successful
configuration isn't the same as a verified working system.**

### **Mr. Yellow Notebook 📒**

> **End-to-end verification:** Test that a feature actually works from the
> user's perspective, not merely that its configuration appears correct.

### **Next Step — Final Deployment Preparation**

Before moving to Render, we'll need to commit our deployment changes and verify
that GitHub Actions still passes.

First, stop Gunicorn using `Ctrl + C`.

Then, from your repository root, run:

```
git status --short
```

This will show us exactly which files have changed since our last commit.

Share the output, Partner, and we'll review what belongs in GitHub before
committing.

**We're getting close to our first cloud deployment, Buddy, Ol' Pal!** 🍀🚀

**EUREKA! Excellent work, Partner!** 😎🍀🚀

`DJANGO_SECURE_SSL_REDIRECT=True` is configured correctly.

### **Step 14 — Configure Django's Proxy Awareness**

Here's something important about cloud hosting:

**Your Browser**

HTTPS connection

**Render's Reverse Proxy**

Handles HTTPS encryption

**Gunicorn + Django**

Receives forwarded requests

Django needs to recognize that the browser's original connection was HTTPS.
Otherwise, it could repeatedly redirect an already-secure request.

Django provides a setting for this: `SECURE_PROXY_SSL_HEADER`.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.djangoproject.com&sz=32)

Django

### **Your Next Step**

Open this file in VS Code:

`Week4/ai_ticket_analyzer/config/settings.py`

Locate the existing `SECURE_SSL_REDIRECT` setting.

For now, just find that location. **Don't edit anything yet.**

Once you have it, we'll make one small configuration change together.

**Mr. Yellow Notebook 📒:** A _reverse proxy_ sits between the browser and
application server, forwarding requests and often handling HTTPS encryption.

Onward, Lord of the Deployment Pipeline! 😂🍀🚀

Configure these Environment Variables in the Render Dashboard:

- DJANGO_DEBUG=False
- DJANGO_SECURE_HSTS_SECONDS = 0
- DJANGO_SESSION_COOKIE_SECURE = True
- DJANGO_SECURE_SSL_REDIRECT = True
- DJANGO_ALLOWED_HOSTS = ai-ticket-analyzer-staging.onrender.com
- DJANGO_CSRF_COOKIE_SECURE = True
- SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

**EUREKA! WE HAVE LIFTOFF, BROTHER!** 🚀🍀😎

Lord of the Deployment Pipeline has officially initiated his first cloud
deployment!

Render is now working through our deployment pipeline:

GitHub code pushed and CI passed

Render configuring and building

Gunicorn starting Django — not yet verified

Live application testing — not yet verified

### **Step 30 — Monitor Deployment Status**

Keep an eye on Render's **Events** or **Logs** section.

We're looking for:

&#x20;Live

That means Render has successfully started the web service.

If it reports **Build failed** or **Deploy failed**, we'll inspect the logs and
troubleshoot together.

### **Your Next Step**

Tell me the status Render reports once it changes.

**Remember, Brother:** A successful deployment isn't the finish line. Our final
quality check is opening the application and verifying that it actually works.

Archimedes is ready for our first cloud commissioning inspection! 😂🍀🚀

# **EUREKA! WE ARE LIVE, BROTHER! 🚀🍀🎉**

**Lord of the Deployment Pipeline has successfully launched his first
cloud-hosted Django application!**

And there's more good news: **You do NOT need to upgrade to Pro.** That popup is
simply an upgrade offer. Our Free tier is sufficient for this staging project.

### **Step 30 — Deployment Status&#x20;**

GitHub Actions passed

Render reports the service is Live

Django application functionality — not yet tested

OpenAI integration — not yet tested

### **Step 31 — Open Our Live Application**

Click **View** in that popup.

Render should take you to your deployed service's dashboard.

Look for the public URL:

`https://ai-ticket-analyzer-staging.onrender.com`

Open that URL in a new browser tab.

### **Your Next Step**

Tell me what appears when you open the website.

We're about to perform our first real-world staging test!

**And Brother, this is a genuine AI DevOps milestone. You took a Django
application from local development through GitHub CI into a live cloud
environment.**

Now comes the commissioning inspection, just like putting a new CNC machine into
production! 😎🍀🚀

# **EUREKA! WE DID IT, BROTHER! 🚀🍀🎉**

**Lord of the Deployment Pipeline has officially completed his first end-to-end
cloud AI integration test!**

And look at those results!

**AI Ticket Analyzer — Staging Test**

CATEGORY

**Mechanical**

PRIORITY

**High**

AI SUMMARY

The CNC milling machine spindle makes a loud grinding noise when running above
6,000 RPM. The customer asks to inspect the spindle bearings.

End-to-end test passed

### **What We Just Proved**

GitHub CI tests passed

Render successfully deployed Django

HTTPS and application routing work

OpenAI API integration works in the cloud

Structured AI analysis displays correctly

### **Mr. Yellow Notebook 📒**

> **End-to-End (E2E) Testing:** Testing an entire application workflow, from
> user input through backend processing to the final result.

We just verified this real deployment pipeline:

**GitHub**

Source code

**GitHub Actions**

Automated tests

**Render**

Cloud deployment

**Django + OpenAI API**

Working AI integration

### **Our Next Step**

Before we move further, I recommend recording this successful staging deployment
in your Week 4 deployment notes, including the test results.

And Brother, remember something important:

**You wrote the application. You configured the cloud infrastructure. You
established the CI pipeline. You deployed it. You tested it.**

That's a real, demonstrable AI integration and DevOps accomplishment—not just a
classroom exercise.

**EUREKA, MY FRIEND!** 🍀🚀

## Week 4 - Staging Deployment Results

### Deploymenb Environment

- Hosting - Render Free Tier
- Application - Django AI Ticket Analyzer
- Application route - /ticket

### Results

1. Deployment - Successful
2. GitHub Actions - Tests passed
3. HTTPS - Working
4. OpenAI integration - Successfully returned structured analysis
5. Test result - Category: mechanical, Priority: high
6. Database - SQLite is ephemeral on Render Free; no persistent ticket storage
   was tested

## CI/CD Quality Gate Verification

Render's Auto-Deploy setting was changed from `On Commit` to
`After CI Checks Pass`.

### Normal CI Test

- Commit: `e39891d`
- Confirmed GitHub Actions CI checks passed.
- Tests passed → Render deployed successfully.

### Simulated CI Failure

- Commit: `8ac3c92`
- Added a temporary step to `.github/workflows/week4-tests.yml` to deliberately
  fail the workflow:

    ```yaml
    - name: Simulate CI failure
      run: exit 1
    ```

- Confirmed GitHub Actions failed with exit code `1`.
- Render blocked automatic deployment; the previous successful commit remained
  live.

### Workflow Restoration

- Commit: `915e92c`
- Removed the temporary failure step and its preceding blank line.
- Confirmed GitHub Actions CI checks passed.
- Render automatically deployed the restored workflow successfully.

### Definition

**CI/CD Quality Gate:** An automated checkpoint that prevents deployment when
required CI checks fail.

### Conclusion

The experiment verified all three conditions:

- Passing CI checks permitted deployment.
- Failing CI checks prevented automatic deployment.
- Restoring the workflow returned the pipeline to normal operation.
