# CST8921 – Cloud Industry Trends
## Lab 6 – Code-First Static Web Delivery on Azure

### Student Information

**Name:** Vijay Xavier Walter  
**Course:** CST8921 – Cloud Industry Trends  
**Lab:** Lab 6 – Code-First Static Web Delivery on Azure

---

# Objective

The objective of this lab was to build and deploy a serverless web application using Azure Storage Static Website hosting and Azure Functions. Instead of manually creating resources through the Azure Portal, the solution used Python SDKs to automate infrastructure provisioning, website configuration, content deployment, and cleanup.

---

# Architecture Diagram

```text
+------------------+
|      User        |
+--------+---------+
         |
         v
+---------------------------+
| Azure Storage Static Site |
| index.html, config.js     |
+------------+--------------+
             |
             | HTTP Request
             v
+---------------------------+
| Azure Function API        |
| /api/visits              |
+------------+--------------+
             |
             v
+---------------------------+
| Azure Table Storage       |
| Visit Counter Data        |
+---------------------------+
```
Note: Azure Front Door was skipped with instructor approval.

# Analysis Questions

## 1. Three failure modes eliminated by code-first approach

- Incorrect Azure settings selected manually in the Portal.
- Missing deployment steps such as enabling Static Website hosting.
- Incorrect content types or cache settings during file upload.

## 2. Why Azure separates control-plane and data-plane permissions

- Control-plane manages Azure resources (create, delete, configure).
- Data-plane manages stored data (blobs, tables, files).
- Separation improves security and follows the principle of least privilege.

## 3. Cache-Control strategy problem

A user may receive new HTML but an old cached JavaScript file, causing the page to break.

Solution: Use asset fingerprinting (content hashing) such as `app.a34f9c.js` so browsers download the correct version.

## 4. Benefits and new risks of using Azure Functions

Benefits:
- Dynamic processing
- Automatic scaling
- No server management

Risks:
- API outages
- Storage failures
- Additional Azure costs

## 5. When edge caching hurts correctness

Example: Product inventory is cached and shows items as available after they are sold out.

Mitigation:
- Use shorter cache times for dynamic data.
- Cache only static content aggressively.

# Issues Encountered

- Storage Blob AuthorizationPermissionMismatch error fixed by assigning Storage Blob Data Owner role.
- Static website returned 404 because Index.html used incorrect capitalization.
- Empty website files were redeployed after saving content correctly.
- API unavailable because Azure-hosted site could not access localhost endpoint.

# Conclusion

This lab demonstrated Azure Storage Static Website hosting, Azure Functions, Infrastructure as Code using Python SDKs, RBAC permissions, and serverless application design.
