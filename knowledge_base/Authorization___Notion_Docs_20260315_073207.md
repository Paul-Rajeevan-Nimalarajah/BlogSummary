# Authorization - Notion Docs

**Source URL:** [https://developers.notion.com/guides/get-started/authorization](https://developers.notion.com/guides/get-started/authorization)
**Date Added:** 2026-03-15T07:32:07.059985

## Keywords
`Authorization`, `Internal integration`, `Public integration`, `OAuth 2.0`, `Notion REST API`, `Integration token`, `Access token`, `Redirect URI`, `Two-way OAuth`, `Notion SDK`

## Detailed Summary
# Comprehensive Technical Summary: Notion Authorization Flows

This report provides an exhaustive technical breakdown of authorization processes for Notion integrations, covering internal and public flows, OAuth 2.0 implementation, and token management.

---

## 1. Overview of Notion Authorization
Authorization is the mechanism by which a Notion integration is granted access to a user’s data. The process is bifurcated based on the integration type:

*   **Internal Integrations:** Tied to a single workspace; requires manual page sharing.
*   **Public Integrations:** Available to any workspace; utilizes OAuth 2.0.
*   **Link Preview Integrations:** A subcategory of public integrations that utilizes **two-way OAuth** (distinct from the standard public flow).

---

## 2. Internal Integrations
Internal integrations allow members to interact with their specific workspace via the Notion REST API.

### Key Characteristics
*   **Scope:** Limited to the workspace where they were created.
*   **Access Control:** Members must manually grant the integration access to specific pages or databases.
*   **Ownership:** Only a Workspace Owner can create an internal integration.

### Configuration and Setup
1.  **Creation:** Created via the integration settings page.
2.  **Token Retrieval:** An **Internal Integration Token** is provided in the "Configuration" tab. This token is static and used for every API request.
3.  **Manual Permissions:** To grant access, a user must:
    *   Navigate to the target Notion page.
    *   Open the `•••` menu (top right).
    *   Select **Add connections**.
    *   Search for and select the integration.

### Technical Implementation (API Requests)
*   **Authentication:** The token must be included in the `Authorization` header.
*   **SDK Usage:** If using the Notion SDK for JavaScript, the token is set during client initialization.
*   **Raw HTTP Headers:** Required headers for non-SDK requests:
    *   `Authorization`: `Bearer <token>`
    *   `Notion-Version`: Specifies the API version.
    *   `Content-type`: `application/json`

---

## 3. Public Integrations
Public integrations are designed for distribution across any Notion workspace and follow the **OAuth 2.0 protocol**.

### Key Differences from Internal Integrations
*   **Scale:** Can be used by any Notion user.
*   **Authorization Flow:** Users grant access through an automated OAuth flow rather than manual per-page sharing (though a page picker is still involved).
*   **User-Level Install:** In public integrations, each individual user in a workspace must follow the auth flow to use the integration.

### Setup and Transformation
*   **Creation:** Select "Public" during the initial creation flow.
*   **Conversion:** Existing internal integrations can be edited and converted to "Public."

---

## 4. The Public Authorization Flow (Step-by-Step)

### Step 1: User Navigation to Authorization URL
The integration directs the user to: `https://api.notion.com/v1/oauth/authorize`.

**Required Parameters:**
*   `client_id`: Unique identifier found in integration settings.
*   `redirect_uri`: The endpoint where the user is sent after granting access.
*   `response_type`: Must be set to `code`.
*   `owner`: Must be set to `user`.
*   `state` (Optional): Used to restore state or prevent CSRF attacks.

**The Authorization Prompt:**
*   **Standard Flow:** Displays integration capabilities. The user clicks "Select pages" to open a page picker.
*   **Page Picker:** Only shows pages where the user has **Full Access**.
*   **Template Option:** Developers can provide a Notion URL as a template. If configured, the template is duplicated into the user's workspace and automatically shared with the integration upon installation.

### Step 2: Redirect with Temporary Code
Upon approval, Notion redirects to the `redirect_uri` with:
*   `code`: A temporary authorization code.
*   `state`: The original state value provided in Step 1.
*   *Note:* If the user denies access, an `error` query parameter is returned instead.

### Step 3: Exchange Code for Access Token
The integration makes a server-side `POST` request to `https://api.notion.com/v1/oauth/token`.

**Authentication:** 
Uses **HTTP Basic Authentication**. The credentials are a colon-delimited string of `CLIENT_ID:CLIENT_SECRET`, which must be **base64 encoded**.

**Request Body (JSON):**
*   `grant_type`: `"authorization_code"`
*   `code`: The temporary code from Step 2.
*   `redirect_uri`: Required if it was provided in the initial authorization URL or if multiple URIs exist in settings.

### Step 4: Notion Response
Notion returns a JSON body containing:
*   `access_token`: Used for all subsequent API requests.
*   `refresh_token`: Used to generate new access tokens.
*   `bot_id`: Identifier for the specific authorization.
*   `workspace_id` / `workspace_name` / `workspace_icon`: Contextual info about the workspace.
*   `duplicated_template_id`: The ID of the new page if a template flow was used.
*   `owner`: Information on who can view/share the integration.

### Step 5: Token Storage and Management
Effective storage is critical for integration functionality:
*   **Database Storage:** Relate the `access_token` and `refresh_token` to specific Notion resource IDs (pages/databases).
*   **Primary Key:** Use the `bot_id` as the primary key for storing authorization records.
*   **Data Retention:** Store all metadata returned in Step 4 to avoid forcing users to re-authorize if requirements change.

### Step 6: Refreshing the Access Token
Access tokens are refreshed by making a `POST` request to `https://api.notion.com/v1/oauth/token`.

**Request Body (JSON):**
*   `grant_type`: `"refresh_token"`
*   `refresh_token`: The token received during the initial exchange.
*   **Result:** Generates a **new access token** and a **new refresh token**.

---

## 5. Error Handling
*   **Public Flow Failures:** If a user cancels or an error occurs, Notion appends an `error` query parameter to the redirect URI.
*   **OAuth Specifications:** Notion utilizes standard OAuth error codes. Integrations should be built to handle these codes gracefully to provide helpful user feedback.

## Full Notes (Original Content)
What is authorization?
Authorization is the process of granting an integration access to a user’s Notion data. That process varies depending on whether or not the integration is public or internal.Link Preview integrations — a subcategory of public integrations — use two-way OAuth, which differs from the authorization flow described in this guide.See the Build a Link Preview integration guide to learn more about Link Preview authorization.
What is an internal integration?
An internal integration allows Notion workspace members to interact with the workspace through the Notion REST API. Each internal integration is tied to a single, specific workspace and only members within the workspace can use the integration. After an internal integration is added to a workspace, members must manually give the integration access to the specific pages or databases that they want it to use.What is a public integration?
Public integrations can be used by any Notion user in any workspace. They allow members to interact with their workspace using Notion’s REST API once the integration has been properly authorized. Public integrations follow the OAuth 2.0 protocol. This allows workspace members to give access to Notion pages directly through the auth flow, without having to open each Notion workspace page directly and manually give permission to the integration. (More on this below.) Public integrations can technically be used without permitting workspace pages access as long as the auth flow is completed and an access token is created — a process which will be described in detail below. For example, if a public integration only needs to interact with the Notion User endpoints, it does not need to be given access to workspace pages. For more details on the differences between public and internal integrations, refer to the getting started page. Read on to learn how to set up the auth flows for internal and public integrations.Internal integration auth flow set-up
To use an internal integration, start by creating your integration in the integration’s settings page. The internal integration will be associated with the workspace of your choice. You are required to be a workspace owner to create an integration.Configuration
tab and retrieve the integration token in this tab.
The integration token will be used to authenticate REST API requests. The integration sends the same token in every API request.
Integration permissions
Before an integration can interact with your Notion workspace page(s), the page must be manually shared with the integration. To share a page with an integration, visit the page in your Notion workspace, click the ••• menu at the top right of a page, scroll down toAdd connections
, and use the search bar to find and select the integration from the dropdown list.
Once the integration is shared, you can start making API requests. If the page is not shared, any API requests made will respond with an error.
Making API requests with an internal integration
Any time your integration is interacting with your workspace, you will need to include the integration token in theAuthorization
header with every API request. However, if you are using Notion’s SDK for JavaScript to interact with the REST API, the token is set once when a client is initialized.
If you are not using the Notion SDK for JavaScript, you will also need to set the
Notion-Version
and Content-type
headers in all of in your requests, like so:JSON
Public integration auth flow set-up
When an integration is made public, any Notion user in any workspace can use it. Since a public integration is not tied to a single workspace with a single integration token, public integrations instead follow the OAuth 2.0 protocol to authorize an integration to interact with a workspace.How to make a public integration
SelectNew Integration
in your integration dashboard and select Public
in the integration Type during the creation flow. You may also edit an existing internal integration to convert to Public
.
Public integration authorization overview
Once your integration has been made public, you can update your integration code to use the public auth flow. As an overview, the authorization flow includes the following steps. Each step will be described in more detail below.Navigate the user to the integration’s authorization URL. This URL is provided in the integration’s settings page.
After the user selects which workspace pages to share, Notion redirects the user to the integration’s redirect URI and includes a
code
query parameter. The redirect URI is the one you specified in your integration’s settings page.You will make a
POST
request to create an access token , which will exchange the temporary code
for an access token.You will store the access token for future API requests. View the API reference docs to learn about available endpoints.
Step 1 - Navigate the user to the integration’s authorization URL
After your integration has been successfully made public in your integration’s settings page, you will be able to access the integration’s secrets in the Configuration tab. Similarly to the internal integrations, these values should be protected and should never be included in source code or version control..env
file using these secrets could look like this:
https://api.notion.com/v1/oauth/authorize
and has the following parameters:
| Parameter | Description | Required |
|---|---|---|
client_id | An identifier for your integration, found in the integration settings. | ✅ |
redirect_uri | The URL where the user should return after granting access. | ✅ |
response_type | Always use code . | ✅ |
owner | Always use user . | ✅ |
state | If the user was in the middle of an interaction or operation, then this parameter can be used to restore state after the user returns. It can also be used to prevent CSRF attacks. |
Prompt for a standard integration with no template option (Default)
In the standard integration permissions flow, a prompt describes the integration capabilities, presented to the user as what the integration would like to be able to do in the workspace. A user can either select pages to grant the integration access to, or cancel the request.error
query param added.
error
query parameter to conditionally update your app’s state as needed.
If the user opts to Select pages
, then a page picker interface opens. A user can search for and select pages and databases to share with the integration from the page picker.
The page picker only displays pages or databases to which a user has full access, because a user needs full access to a resource in order to be able to share it with an integration.
Allow access
, they are then redirected to the redirect_uri
with a temporary authorization code
. If the user denies access, they are redirected to the redirect_uri
with an error
query parameter.
If the user clicks Allow access
and the rest of the auth flow is not completed, the integration will not have access to the pages that were selected.
Prompt for an integration with a Notion template option
Public integrations offer the option of providing a public Notion page to use as a template during the auth flow. To add a template to your workspace, complete the following steps:- Choose a public page in your workspace that you want users to be able to duplicate.
- Navigate to your integration’s settings and go to the Basic Information tab.
- Scroll to the bottom of your distribution settings and add the URL of the Notion page you selected to the Notion URL for optional template input.
Next
.
- The integration is added to the user’s workspace.
- The template is duplicated as a new page in the workspace.
- The new page is shared with the integration.
After a user installs a public integration, only that user is able to interact or share pages and databases with the integration. Unlike internal integrations, if multiple members in a workspace want to use a public integration, each prospective user needs to individually follow the auth flow for the integration.
Cancel
the request, then a failure is triggered. Build your integration to handle these cases gracefully, as needed.
In some cases, Notion redirects the user to the redirect_uri
that you set up when you created the public integration, along with an error
query parameter. Notion uses the common error codes in the OAuth specification. Use the error
code to create a helpful prompt for the user when they’re redirected here.
Step 2 - Notion redirects the user to the integration’s redirect URI and includes a code
parameter
When you first created the public integration, you specified a redirect URI. If the user follows the prompt to Allow access
for the integration, then Notion generates a temporary code
and sends a request to the redirect URI with the following information in the query string:
| Parameter | Description | Required |
|---|---|---|
code | A temporary authorization code. | ✅ |
state | The value provided by the integration when the user was prompted for access. |
code
query parameter provided in the redirect. How you retrieve this value will vary depending on your app’s tech stack.
In a React component, for example, the query parameters are made available through the useRouter()
hook:
Step 3 - Send the code
in a POST
request to the Notion API
The integration needs to exchange the temporary code
for an access_token
.
To set up this step, retrieve the code
from the redirect URI.
Next, you will need to send the code
as part of a POST
request to Notion’s token endpoint: https://api.notion.com/v1/oauth/token.
This endpoint is described in more detail in the API reference docs for creating a token.
The request is authorized using HTTP Basic Authentication. The credential is a colon-delimited combination of the integration’s CLIENT_ID
and CLIENT_SECRET
, like so:
base64
encoded before being added to the Authorization
header.
The body of the request contains the following JSON-encoded fields:
| Field | Type | Description | Required |
|---|---|---|---|
"grant_type" | string | Always use "authorization_code" . | ✅ |
"code" | string | The temporary authorization code received in the incoming request to the "redirect_uri" . | ✅ |
"redirect_uri" | string | The "redirect_uri" that was provided in the Authorization step. | ✅/❌* * If the redirect URI was supplied as a query param in the Authorization URL, this field is required. If there are more than one redirect URIs included in your integration settings, this field is required. Otherwise, it is not allowed. Learn more in the Create a token page. |
Step 4 - Notion responds with an access_token
, refresh_token
, and additional information
Notion responds to the request with an access_token
, refresh_token
, and additional information. The access_token
will be used to authenticate subsequent Notion REST API requests. The refresh_token
will be used to refresh the access token, which generates a new access_token
.
The response contains the following JSON-encoded fields:
| Field | Type | Description | Not null |
|---|---|---|---|
"access_token" | string | An access token used to authorize requests to the Notion API. | ✅ |
"refresh_token" | string | A refresh token used to generate a new access token | ✅ |
"bot_id" | string | An identifier for this authorization. | ✅ |
"duplicated_template_id" | string | The ID of the new page created in the user’s workspace. The new page is a duplicate of the template that the developer provided with the integration. If the developer didn’t provide a template for the integration, then the value is null . | |
"owner" | object | An object containing information about who can view and share this integration. { "workspace": true } is returned for installations of workspace-level tokens. For user level tokens, a user object is returned. | ✅ |
"workspace_icon" | string | A URL to an image that can be used to display this authorization in the UI. | |
"workspace_id" | string | The ID of the workspace where this authorization took place. | ✅ |
"workspace_name" | string | A human-readable name that can be used to display this authorization in the UI. |
code
for an access_token
, then the response contains a JSON-encoded body with an "error"
field. Notion uses the common error codes from the OAuth specification.
Step 5 - The integration stores the access_token
and refresh_token
for future requests
You need to set up a way for your integration to store both the access_token
and refresh_token
that it receives. The access_token
is used to make authorized requests to the Notion API, and the refresh_token
is used to generate a new access_token
.
Tips for storing and using token access
- Setting up a database is a typical solution for storing access tokens. If you’re using a database, then build relations between an
access_token
,refresh_token
, and the corresponding Notion resources that your integration accesses with that token. For example, if you store a Notion database or page ID, relate those records with the correctaccess_token
that you use to authorize requests to read or write to that database or page, and therefresh_token
for ongoing token lifecycle support.. - Store all of the information that your integration receives with the
access_token
andrefresh_token
. You never know when your UI or product requirements might change and you’ll need this data. It’s really hard (or impossible) to send users to repeat the authorization flow to generate the information again. - The
bot_id
returned along with your tokens should act as your primary key when storing information.
Step 6 - Refreshing an access token
Refreshing an access token will generate a new access token and a new refresh token. You will need to send therefresh_token
provided from Step 4 as part of a POST
request to Notion’s token endpoint: https://api.notion.com/v1/oauth/token.
This endpoint is described in more detail in the API reference docs for refreshing a token.
The request is authorized using HTTP Basic Authentication. The credential is a colon-delimited combination of the integration’s CLIENT_ID
and CLIENT_SECRET
, like so:
base64
encoded before being added to the Authorization
header.
The body of the request contains the following JSON-encoded fields:
| Field | Type | Description | Required |
|---|---|---|---|
"grant_type" | string | Always use "refresh_token" . | ✅ |
"refresh_token" | string | The "refresh_token" returned in the Authorization step. | ✅ |
refresh_token
for a new access token and new refresh token
