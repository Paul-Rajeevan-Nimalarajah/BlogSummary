# Build your first integration - Notion Docs

**Source URL:** [https://developers.notion.com/guides/get-started/create-a-notion-integration](https://developers.notion.com/guides/get-started/create-a-notion-integration)
**Date Added:** 2026-03-15T07:17:47.736435

## Keywords
`Notion SDK for JavaScript`, `Express.js`, `Notion API`, `internal integration`, `API authentication`, `environment variables`, `Node.js`, `POST request`, `database creation`, `client-side JavaScript`

## Detailed Summary
# Technical Summary: Building a Notion Database Integration

This guide provides a comprehensive technical walkthrough for building an internal Notion integration. The primary objective is to create a web application that uses an HTML form to generate a new database within a Notion workspace.

---

## 1. Project Overview and Goals
The integration enables a user to interact with a web form to trigger Notion API actions. By the completion of the guide, the application supports:
*   Creating a new database.
*   Adding a new page to that database.
*   Adding content to the new page.
*   Adding comments to the page content.

---

## 2. Technical Requirements
To successfully build this integration, the following are required:
*   **Accounts/Roles:** A Notion account with **Workspace Owner** permissions.
*   **Knowledge Base:** Proficiency in HTML, JavaScript, and Express.js.
*   **Environment:** 
    *   Node.js and npm installed locally.
    *   **Notion SDK for JavaScript:** While not strictly required (public API requests can be made manually), it is recommended for ease of use.
    *   **Express.js:** Used for the server-side logic.

---

## 3. Initial Configuration in Notion
Before writing code, the integration must be registered and authorized within Notion:

### Creating the Integration
*   Navigate to the Notion integrations dashboard to create a new internal or public integration.

### Authentication and Security
*   **API Secret:** Obtain the "Internal Integration Secret" from the Configuration tab.
*   **Security Best Practices:** 
    *   Store the secret in environment variables.
    *   Never commit the secret to version control.
    *   If exposed, use the "refresh" feature to generate a new secret.

### Granting Permissions
Integrations do not have access to the entire workspace by default.
1.  Select a parent page in Notion where the new database will reside.
2.  Explicitly "Invite" or give the integration permission to read/write to that specific page.
3.  The integration will then have access to that page and all its children.

---

## 4. Local Development Setup
The project structure consists of three primary files:

*   **`index.html`**: Contains the client-side markup (HTML).
*   **`client.js`**: Handles client-side logic and interactions.
*   **`server.js`**: Contains server-side JavaScript, Express endpoints, and Notion API request logic.

### Installation and Environment
1.  **Clone the Repository:** Download the project files.
2.  **Install Dependencies:** Use npm to install `express`, `dotenv`, and `@notionhq/client`.
3.  **Environment Variables (`.env`):**
    *   `NOTION_KEY`: Your Internal Integration Secret.
    *   `NOTION_PAGE_ID`: The 32-character string found at the end of the parent page's URL.
    *   **Note:** Add `.env` to `.gitignore` to prevent accidental data leaks.
4.  **Execution:** Run the project locally using `node server.js`.

---

## 5. Implementation Workflow: Creating a Database

### Step 1: Client-Side UI (`index.html`)
The HTML file defines the user interface:
*   A `<form>` element to capture user input.
*   A text input field for the **Database Name**.
*   A submit button to trigger the process.
*   An empty table cell with the ID `dbResponse` used to display the API response.
*   The `client.js` file is linked in the `<head>` to manage form interaction.

### Step 2: Form Submission Handling (`client.js`)
This script captures the user's action without exposing sensitive keys:
*   Uses `getElementById()` to select the form.
*   Attaches an `async` function to the `onsubmit` event.
*   Sends a request to the local server's `/databases` endpoint.
*   **Security Note:** The actual API request to Notion is performed server-side to keep the API secret hidden from the client/browser.

### Step 3: Server and SDK Initialization (`server.js`)
The server acts as the bridge between the UI and Notion:
*   **File Serving:** Configured to serve `index.html` at the root URL (`/`).
*   **SDK Setup:** Imports the Notion SDK and initializes a new `Client` instance.
*   **Authentication:** The client is authenticated using `process.env.NOTION_KEY`.

### Step 4: Processing the POST Request (`server.js`)
The server listens for the form data:
*   **Endpoint:** `app.post("/databases", ...)` handles the incoming request.
*   **Notion API Call:** Uses `notion.databases.create()`.
*   **Parameters:** 
    *   `parent`: Uses the `NOTION_PAGE_ID` from environment variables.
    *   `title`: Extracted from the request body (`request.body.dbName`).
*   **Response:** The server sends the Notion API response back to the client-side script.

### Step 5: Rendering the API Response (`index.html` & `client.js`)
Once the API responds, the UI is updated via the `appendApiResponse()` function:
*   **Data Extraction:** The function parses the JSON response, specifically looking for the new database's ID (`data.id`) and URL.
*   **UI Update:** 
    *   Appends a paragraph indicating success or error.
    *   If successful, it creates an anchor (`<a>`) tag using the `url` property from the Notion response, allowing the user to click through directly to the new database in Notion.

## Full Notes (Original Content)
Integration overview
In this guide, we’re going to build an internal Notion integration that can create a new database in your Notion workspace via a web form.Today’s goals
This guide will demonstrate how to build an HTML form that will create a new Notion database when submitted. By the end of this guide, we’ll have a functional app that looks like this:- Add a new page to the database
- Add content to the new page
- Add a comment to the page content
Requirements
To follow along with this guide, you will need:- A Notion account.
- To be a Workspace Owner in the workspace you’re using. You can create a new workspace for testing purposes otherwise.
- Knowledge of HTML and JavaScript. We’ll use Express.js for a server, as well.
- npm and Node.js installed locally to use the Notion SDK for JavaScript and Express.js
SDK usage is recommended, but not requiredThe sample code shown below uses the Notion SDK for JavaScript to make public API requests.Using the Notion SDK for JavaScript is not required to build a Notion integration, but many JavaScript developers prefer it due to its ease of use.
Getting started
Create your integration in Notion
The first step to building any integration (internal or public) is to create a new integration in Notion’s integrations dashboard.Get your API secret
API requests require an API secret to be successfully authenticated. Visit theConfiguration
tab to get your integration’s API secret (or “Internal Integration Secret”).
Keep your API secret a secret!Any value used to authenticate API requests should always be kept secret. Use environment variables and avoid committing sensitive data to your version control history.If you do accidentally expose it, remember to “refresh” your secret.
Give your integration page permissions
The database that we’re about to create will be added to a parent Notion page in your workspace. For your integration to interact with the page, it needs explicit permission to read/write to that specific Notion page. To give the integration permission, you will need to:
Your integration can now make API requests related to this Notion page and any of its children.
If you are building a public integration, use the authorization instructions included in the Authorization guide instead.
Setting up the demo locally
In this example, we’ll have three key files:index.html
, which will contain our client-side markdown (HTML).client.js
, which will contain our client-side JavaScript code.server.js
, which will contain our server-side JavaScript code. This file contains all the endpoints to make requests to Notion’s public API, as well as to serve theindex.html
file. (More on that below.)
Various examples are availableThis integration includes frontend code, but integrations can be server-side only, as well. See more examples of different integration use cases in GitHub.
Clone demo repo
To run this project locally, clone the repo and install its dependencies (Express.js, dotenv, and Notion’s SDK for JavaScript):Shell
Environment variables
In your.env
file, add the following variables:
.env
Getting Started
to NOTION_KEY
, as well as a page ID (NOTION_PAGE_ID
) for the page that you gave the integration permission to update.
How database IDs workWhen using the API to create a database, the parent of a database must be a Notion page or a wiki database. To get the ID of the page, locate the 32-character string at the end of the page’s URL.
.env
to your .gitignore
file to ensure you don’t accidentally share these values.
Running the project locally
To run this project locally, you will need to enter the following command in your terminal:Creating a new database
Step 1 - Adding a database form (index.html
)
In our index.html
file, we need a form for the user to create a new database and an area for the API response to be displayed. This is how the user will initiate a public API request.
<body>
, notice the <form>
element and an empty table cell with the ID dbResponse
. The latter is where we’ll append the Notion API response information.
The database form includes two inputs:
- A text input for the database name
- A submit input to submit the form
client.js
file is included in the document’s <head>
tag, which allows us to apply client-side JavaScript to interact with these HTML elements.
Step 2 - Handling the form submission (client.js
)
In client.js
, we can write a function to describe what should happen when the database form is submitted. In short, we want to make a request to server.js
to then make an API request to Notion. The actual Notion API request will happen server-side to avoid exposing our API secret in the client. (In other words, it’s more secure!)
getElementbyId()
.
Next, we attach an async function to the onsubmit
event that will make a request to our local server’s /databases
endpoint. (This endpoint will be described below in our server.js
code.) The function is asynchronous because we need to wait for a response from our server before proceeding.
The response is then appended to our index.html
document. (More on this below.)
Step 3 - Importing the Notion SDK (server.js
)
Let’s start by looking at our server.js
file without the Notion-related endpoints:
/
(e.g., localhost:<port>/
) and respond with the index.html
file. That’s how the app knows to render our index.html
code when the server is started.
To use the SDK, we import it at the top of server.js
. We also initialize a new Notion Client instance and set the auth
option to the Notion API secret already set in the environment variables:
Step 4 - Handling the form’s POST request (server.js
)
Staying in server.js
, we can add the following code that will be invoked when the database form makes a POST request to /databases
:
app.post()
indicates this endpoint is for POST requests, and the first argument ("/databases"
) indicates this function corresponds to requests made to the /databases
path, as we did in our client-side code above.
Next, we can actually interact with the Notion API.
To create a new database, we’ll use the Create a database endpoint:
server.js
, not client.js
.)
In this example, the title of the database should also be set. The title was provided in the form the user submitted, which we can access from the request’s body (request.body.dbName
).
client.js
:
client.js
).
Step 5 - Displaying the response (index.html
)
Let’s first look at an example of the object the /databases
endpoint responds with, which includes the object that gets returned from the Notion API when we create a new database:
data.id
). The ID will be required to make API requests to the Create a page endpoint, which is the next form in our completed demo’s UI.
Knowing this JSON structure, let’s now look at how appendApiResponse()
works:
appendApiResponse(res, form)
accepts two parameters: the response (shown above) and the HTML element where we will append the response — in this case, an empty table cell next to the database form.
In this function, we first add a paragraph element to show the response message (i.e., whether it was a success or the error).
<a>
) tag. This allows the user to visit the database directly in Notion.
url
property, which is why we check for it.)
Once this is done, our HTML document is updated and the form submission is officially complete.
