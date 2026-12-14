# Practical 8: HTTP Method Detection and Testing

## Objective

Identify HTTP methods supported by a lab Apache Tomcat server and assess the risks of unnecessary or improperly restricted methods such as PUT, DELETE, and TRACE.

## Lab Environment

- Target: `http://localhost:8080/`
- Lab: Vulhub Tomcat CVE-2017-12615
- Tools: Docker Compose, cURL, Nmap

## Setup

```sh
git clone https://github.com/vulhub/vulhub.git
cd vulhub/tomcat/CVE-2017-12615
docker compose up -d
```

Use this isolated lab only. The practical describes Tomcat 8.5.19 and CVE-2017-12615; the observed PUT behavior by itself does not establish that all exploit conditions are met.

## Procedure

1. Check allowed methods: `curl -i -X OPTIONS http://localhost:8080/`. Review the response and any `Allow` header.
2. Test TRACE with a harmless header: `curl -i -X TRACE http://localhost:8080/ -H 'X-Custom-Header: test123'`. Determine from the response whether the request is reflected.
3. Enumerate methods with Nmap: `nmap -p 8080 --script http-methods localhost`.
4. In the lab, test a PUT upload as documented. For a text resource:

   ```sh
   curl -i -X PUT http://localhost:8080/test.txt \
     -H 'Content-Type: text/plain' \
     --data 'This file was uploaded via PUT method'
   curl -i http://localhost:8080/test.txt
   ```

5. Attempt deletion and verify the result:

   ```sh
   curl -i -X DELETE http://localhost:8080/test.txt
   curl -i http://localhost:8080/test.txt
   ```

6. The source also tests uploading `shell.jsp` via PUT and accessing it. Record actual status codes and response bodies. Its reported JSP deletion attempt returned HTTP 405; behavior can differ by resource and configuration.

## Security Analysis and Remediation

Unrestricted PUT can allow unauthorized uploads, DELETE can remove resources, TRACE can reflect request data, and OPTIONS can disclose supported methods. Disable methods that are not needed, enforce authorization for file operations, validate uploads, prevent executable uploads, update Tomcat, and monitor server logs.

## Result

The practical compares method discovery with controlled PUT and DELETE requests. Record the actual lab responses; a method may be allowed for one resource type and rejected for another.
