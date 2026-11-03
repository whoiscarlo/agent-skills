---

excalidraw-plugin: parsed
tags: [excalidraw]

---
==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠==


# Excalidraw Data

## Text Elements
signup: one new user signing up ^WKbsDE5k

A made-up example. Read top to bottom.
Colours: blue = code step, purple = paid call, green = database,
light green = a table written, yellow = decision, red = stops. ^oDiPCFdc

handleSignup ^KkHnVm5u

the form posts an email and a password ^onrNZGmw

Is the email new? ^ZVR3Mv2R

Stop: show 'that email already has an account'
nothing is saved ^zmn395WX

no ^xvVsnu5e

hashPassword ^b8hFLebm

bcrypt, cost 12. Example: 'hunter2' becomes
'$2b$12$...', 60 characters long ^5d8mTwcY

yes ^SUAKckZq

createUser ^NEPeLHXp

saves the user and their first login session ^AnKkGZqB

DB (Postgres) ^yXySg6vL

public.user ^4R5by4QN

email, password hash, created_at ^xBB3TgSN

public.session ^g9Md3rXF

user id, token, expires in 30 days ^byFxLLJB

sendWelcomeEmail ^PUiRzoWS

one paid call to the email service, about $0.001 ^DyYfto5j

Email sent? ^Wujjmg32

no: retry,
up to 3 times ^ik4giRvj

Done: show the dashboard
the user is logged in, even if the email failed ^dEPtV3H2

yes ^Lt6QLwdi

%%
## Drawing
```json
{
 "type": "excalidraw",
 "version": 2,
 "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
 "elements": [
  {
   "id": "WKbsDE5k",
   "type": "text",
   "x": 0,
   "y": -170.0,
   "width": 486.08000000000004,
   "height": 35.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 404285458,
   "version": 1,
   "versionNonce": 1570621945,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "signup: one new user signing up",
   "originalText": "signup: one new user signing up",
   "fontSize": 28,
   "fontFamily": 7,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "baseline": 25,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "oDiPCFdc",
   "type": "text",
   "x": 0,
   "y": -115.0,
   "width": 716.8000000000001,
   "height": 75.0,
   "angle": 0,
   "strokeColor": "#495057",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 300026768,
   "version": 1,
   "versionNonce": 1033639717,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "A made-up example. Read top to bottom.\nColours: blue = code step, purple = paid call, green = database,\nlight green = a table written, yellow = decision, red = stops.",
   "originalText": "A made-up example. Read top to bottom.\nColours: blue = code step, purple = paid call, green = database,\nlight green = a table written, yellow = decision, red = stops.",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "baseline": 18,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "FmdD5nHQ",
   "type": "rectangle",
   "x": 0,
   "y": 0,
   "width": 820,
   "height": 90.0,
   "angle": 0,
   "strokeColor": "#1971c2",
   "backgroundColor": "#e7f5ff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "DQCm7JUc"
   ],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 265695474,
   "version": 1,
   "versionNonce": 1703729685,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "arrow",
     "id": "jh9XxeUp"
    }
   ],
   "updated": 1793400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "KkHnVm5u",
   "type": "text",
   "x": 12,
   "y": 12,
   "width": 796,
   "height": 35.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "DQCm7JUc"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 776213900,
   "version": 1,
   "versionNonce": 442620899,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "handleSignup",
   "originalText": "handleSignup",
   "fontSize": 28,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "baseline": 25,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "onrNZGmw",
   "type": "text",
   "x": 12,
   "y": 53.0,
   "width": 796,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "DQCm7JUc"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 269676600,
   "version": 1,
   "versionNonce": 255985077,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "the form posts an email and a password",
   "originalText": "the form posts an email and a password",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "baseline": 18,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "qPhukd2W",
   "type": "rectangle",
   "x": 0,
   "y": 160.0,
   "width": 820,
   "height": 49.0,
   "angle": 0,
   "strokeColor": "#f08c00",
   "backgroundColor": "#fff3bf",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 1999744785,
   "version": 1,
   "versionNonce": 1946412081,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "ZVR3Mv2R"
    },
    {
     "type": "arrow",
     "id": "jh9XxeUp"
    },
    {
     "type": "arrow",
     "id": "o4fE6FTg"
    },
    {
     "type": "arrow",
     "id": "KFMKQtQA"
    }
   ],
   "updated": 1793400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "ZVR3Mv2R",
   "type": "text",
   "x": 12,
   "y": 172.0,
   "width": 796,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 351564608,
   "version": 1,
   "versionNonce": 1289560150,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "Is the email new?",
   "originalText": "Is the email new?",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "qPhukd2W",
   "baseline": 18,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "jh9XxeUp",
   "type": "arrow",
   "x": 410.0,
   "y": 90.0,
   "width": 0.0,
   "height": 70.0,
   "angle": 0,
   "strokeColor": "#495057",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 314395343,
   "version": 1,
   "versionNonce": 507088657,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     0.0,
     70.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "FmdD5nHQ",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "qPhukd2W",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "icLzXKhc",
   "type": "rectangle",
   "x": 930,
   "y": 147.5,
   "width": 620,
   "height": 74.0,
   "angle": 0,
   "strokeColor": "#e03131",
   "backgroundColor": "#ffe3e3",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 168393880,
   "version": 1,
   "versionNonce": 333377415,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "zmn395WX"
    },
    {
     "type": "arrow",
     "id": "o4fE6FTg"
    }
   ],
   "updated": 1793400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "zmn395WX",
   "type": "text",
   "x": 942,
   "y": 159.5,
   "width": 596,
   "height": 50.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1504004732,
   "version": 1,
   "versionNonce": 2133201996,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "Stop: show 'that email already has an account'\nnothing is saved",
   "originalText": "Stop: show 'that email already has an account'\nnothing is saved",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "icLzXKhc",
   "baseline": 18,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "o4fE6FTg",
   "type": "arrow",
   "x": 820,
   "y": 184.5,
   "width": 110,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#495057",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 279172787,
   "version": 1,
   "versionNonce": 260573196,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0.0
    ],
    [
     110,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "qPhukd2W",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "icLzXKhc",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "xvVsnu5e",
   "type": "text",
   "x": 859.0,
   "y": 152.5,
   "width": 22.400000000000002,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#495057",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1222328496,
   "version": 1,
   "versionNonce": 1656961616,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "no",
   "originalText": "no",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "baseline": 18,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "9tYBfYLq",
   "type": "rectangle",
   "x": 0,
   "y": 291.5,
   "width": 820,
   "height": 115.0,
   "angle": 0,
   "strokeColor": "#1971c2",
   "backgroundColor": "#e7f5ff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "DP2UJyRb"
   ],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 502922617,
   "version": 1,
   "versionNonce": 2120395275,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "arrow",
     "id": "KFMKQtQA"
    },
    {
     "type": "arrow",
     "id": "qaKrSYpZ"
    }
   ],
   "updated": 1793400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "b8hFLebm",
   "type": "text",
   "x": 12,
   "y": 303.5,
   "width": 796,
   "height": 35.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "DP2UJyRb"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1193309984,
   "version": 1,
   "versionNonce": 588093311,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "hashPassword",
   "originalText": "hashPassword",
   "fontSize": 28,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "baseline": 25,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "5d8mTwcY",
   "type": "text",
   "x": 12,
   "y": 344.5,
   "width": 796,
   "height": 50.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "DP2UJyRb"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1633982922,
   "version": 1,
   "versionNonce": 991070208,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "bcrypt, cost 12. Example: 'hunter2' becomes\n'$2b$12$...', 60 characters long",
   "originalText": "bcrypt, cost 12. Example: 'hunter2' becomes\n'$2b$12$...', 60 characters long",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "baseline": 18,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "KFMKQtQA",
   "type": "arrow",
   "x": 410.0,
   "y": 209.0,
   "width": 0.0,
   "height": 82.5,
   "angle": 0,
   "strokeColor": "#495057",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 2082899072,
   "version": 1,
   "versionNonce": 783156688,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     0.0,
     82.5
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "qPhukd2W",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "9tYBfYLq",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "SUAKckZq",
   "type": "text",
   "x": 418.0,
   "y": 248.25,
   "width": 33.6,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#495057",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1368426742,
   "version": 1,
   "versionNonce": 538981927,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "yes",
   "originalText": "yes",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "baseline": 18,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "v7iqsuyD",
   "type": "rectangle",
   "x": 0,
   "y": 476.5,
   "width": 820,
   "height": 90.0,
   "angle": 0,
   "strokeColor": "#1971c2",
   "backgroundColor": "#e7f5ff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "bbbGgrbD"
   ],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 1961269854,
   "version": 1,
   "versionNonce": 1685254564,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "arrow",
     "id": "qaKrSYpZ"
    },
    {
     "type": "arrow",
     "id": "jZKvkBzj"
    },
    {
     "type": "arrow",
     "id": "kKjiB8e2"
    }
   ],
   "updated": 1793400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "NEPeLHXp",
   "type": "text",
   "x": 12,
   "y": 488.5,
   "width": 796,
   "height": 35.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "bbbGgrbD"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 225810526,
   "version": 1,
   "versionNonce": 439717025,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "createUser",
   "originalText": "createUser",
   "fontSize": 28,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "baseline": 25,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "AnKkGZqB",
   "type": "text",
   "x": 12,
   "y": 529.5,
   "width": 796,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "bbbGgrbD"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 302003102,
   "version": 1,
   "versionNonce": 893149981,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "saves the user and their first login session",
   "originalText": "saves the user and their first login session",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "baseline": 18,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "qaKrSYpZ",
   "type": "arrow",
   "x": 410.0,
   "y": 406.5,
   "width": 0.0,
   "height": 70.0,
   "angle": 0,
   "strokeColor": "#495057",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 2036465043,
   "version": 1,
   "versionNonce": 527603372,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     0.0,
     70.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "9tYBfYLq",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "v7iqsuyD",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "H7hfggVF",
   "type": "rectangle",
   "x": 930,
   "y": 497.0,
   "width": 620,
   "height": 49.0,
   "angle": 0,
   "strokeColor": "#2f9e44",
   "backgroundColor": "#d3f9d8",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 618979931,
   "version": 1,
   "versionNonce": 438892468,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "yXySg6vL"
    },
    {
     "type": "arrow",
     "id": "jZKvkBzj"
    },
    {
     "type": "arrow",
     "id": "4xYZFQGQ"
    },
    {
     "type": "arrow",
     "id": "4sKq5pgt"
    }
   ],
   "updated": 1793400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "yXySg6vL",
   "type": "text",
   "x": 942,
   "y": 509.0,
   "width": 596,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 99195380,
   "version": 1,
   "versionNonce": 881391735,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "DB (Postgres)",
   "originalText": "DB (Postgres)",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "H7hfggVF",
   "baseline": 18,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "jZKvkBzj",
   "type": "arrow",
   "x": 820,
   "y": 521.5,
   "width": 110,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#495057",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1280285447,
   "version": 1,
   "versionNonce": 390887331,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0.0
    ],
    [
     110,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "v7iqsuyD",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "H7hfggVF",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "v7SjZLY2",
   "type": "rectangle",
   "x": 1000,
   "y": 564.0,
   "width": 550,
   "height": 90.0,
   "angle": 0,
   "strokeColor": "#2f9e44",
   "backgroundColor": "#f4fce3",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "rQq43z7N"
   ],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 956887592,
   "version": 1,
   "versionNonce": 1415900355,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "arrow",
     "id": "4xYZFQGQ"
    }
   ],
   "updated": 1793400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "4R5by4QN",
   "type": "text",
   "x": 1012,
   "y": 576.0,
   "width": 526,
   "height": 35.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "rQq43z7N"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 2116481899,
   "version": 1,
   "versionNonce": 1527129487,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "public.user",
   "originalText": "public.user",
   "fontSize": 28,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "baseline": 25,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "xBB3TgSN",
   "type": "text",
   "x": 1012,
   "y": 617.0,
   "width": 526,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "rQq43z7N"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1478675320,
   "version": 1,
   "versionNonce": 1920828234,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "email, password hash, created_at",
   "originalText": "email, password hash, created_at",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "baseline": 18,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "4xYZFQGQ",
   "type": "arrow",
   "x": 960,
   "y": 546.0,
   "width": 40,
   "height": 63.0,
   "angle": 0,
   "strokeColor": "#2f9e44",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 2018978167,
   "version": 1,
   "versionNonce": 844846558,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0.0
    ],
    [
     0,
     63.0
    ],
    [
     40,
     63.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "H7hfggVF",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "v7SjZLY2",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "XPgqq6Ag",
   "type": "rectangle",
   "x": 1000,
   "y": 672.0,
   "width": 550,
   "height": 90.0,
   "angle": 0,
   "strokeColor": "#2f9e44",
   "backgroundColor": "#f4fce3",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "6tHa3wzN"
   ],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 1477498383,
   "version": 1,
   "versionNonce": 364120812,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "arrow",
     "id": "4sKq5pgt"
    }
   ],
   "updated": 1793400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "g9Md3rXF",
   "type": "text",
   "x": 1012,
   "y": 684.0,
   "width": 526,
   "height": 35.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "6tHa3wzN"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1700113407,
   "version": 1,
   "versionNonce": 1989259376,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "public.session",
   "originalText": "public.session",
   "fontSize": 28,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "baseline": 25,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "byFxLLJB",
   "type": "text",
   "x": 1012,
   "y": 725.0,
   "width": 526,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "6tHa3wzN"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 649187325,
   "version": 1,
   "versionNonce": 1998679711,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "user id, token, expires in 30 days",
   "originalText": "user id, token, expires in 30 days",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "baseline": 18,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "4sKq5pgt",
   "type": "arrow",
   "x": 960,
   "y": 546.0,
   "width": 40,
   "height": 171.0,
   "angle": 0,
   "strokeColor": "#2f9e44",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1504988819,
   "version": 1,
   "versionNonce": 669638768,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0.0
    ],
    [
     0,
     171.0
    ],
    [
     40,
     171.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "H7hfggVF",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "XPgqq6Ag",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "mmJBA4xs",
   "type": "rectangle",
   "x": 0,
   "y": 832.0,
   "width": 820,
   "height": 90.0,
   "angle": 0,
   "strokeColor": "#9c36b5",
   "backgroundColor": "#f3d9fa",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "d8N58PBS"
   ],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 441402618,
   "version": 1,
   "versionNonce": 598077321,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "arrow",
     "id": "kKjiB8e2"
    },
    {
     "type": "arrow",
     "id": "RNTC2Gie"
    },
    {
     "type": "arrow",
     "id": "eWqipiNv"
    }
   ],
   "updated": 1793400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "PUiRzoWS",
   "type": "text",
   "x": 12,
   "y": 844.0,
   "width": 796,
   "height": 35.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "d8N58PBS"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1799645191,
   "version": 1,
   "versionNonce": 562957180,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "sendWelcomeEmail",
   "originalText": "sendWelcomeEmail",
   "fontSize": 28,
   "fontFamily": 7,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "baseline": 25,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "DyYfto5j",
   "type": "text",
   "x": 12,
   "y": 885.0,
   "width": 796,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [
    "d8N58PBS"
   ],
   "frameId": null,
   "roundness": null,
   "seed": 1806584668,
   "version": 1,
   "versionNonce": 561623934,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "one paid call to the email service, about $0.001",
   "originalText": "one paid call to the email service, about $0.001",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "baseline": 18,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "kKjiB8e2",
   "type": "arrow",
   "x": 410.0,
   "y": 566.5,
   "width": 0.0,
   "height": 265.5,
   "angle": 0,
   "strokeColor": "#495057",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 786442398,
   "version": 1,
   "versionNonce": 16889874,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     0.0,
     265.5
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "v7iqsuyD",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "mmJBA4xs",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "24KMKgqx",
   "type": "rectangle",
   "x": 0,
   "y": 992.0,
   "width": 820,
   "height": 49.0,
   "angle": 0,
   "strokeColor": "#f08c00",
   "backgroundColor": "#fff3bf",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 516841822,
   "version": 1,
   "versionNonce": 265236939,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "Wujjmg32"
    },
    {
     "type": "arrow",
     "id": "RNTC2Gie"
    },
    {
     "type": "arrow",
     "id": "eWqipiNv"
    },
    {
     "type": "arrow",
     "id": "KS9JfQyG"
    }
   ],
   "updated": 1793400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "Wujjmg32",
   "type": "text",
   "x": 12,
   "y": 1004.0,
   "width": 796,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 455736474,
   "version": 1,
   "versionNonce": 244051093,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "Email sent?",
   "originalText": "Email sent?",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "24KMKgqx",
   "baseline": 18,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "RNTC2Gie",
   "type": "arrow",
   "x": 410.0,
   "y": 922.0,
   "width": 0.0,
   "height": 70.0,
   "angle": 0,
   "strokeColor": "#495057",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 119682499,
   "version": 1,
   "versionNonce": 272167094,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     0.0,
     70.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "mmJBA4xs",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "24KMKgqx",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "eWqipiNv",
   "type": "arrow",
   "x": 0,
   "y": 1016.5,
   "width": 60,
   "height": 139.5,
   "angle": 0,
   "strokeColor": "#495057",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1190502837,
   "version": 1,
   "versionNonce": 1942810372,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0.0
    ],
    [
     -60,
     0.0
    ],
    [
     -60,
     -139.5
    ],
    [
     0,
     -139.5
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "24KMKgqx",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "mmJBA4xs",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "ik4giRvj",
   "type": "text",
   "x": -219.60000000000002,
   "y": 946.75,
   "width": 145.60000000000002,
   "height": 50.0,
   "angle": 0,
   "strokeColor": "#495057",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1114940396,
   "version": 1,
   "versionNonce": 870111104,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "no: retry,\nup to 3 times",
   "originalText": "no: retry,\nup to 3 times",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "baseline": 18,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "6eJcHbeW",
   "type": "rectangle",
   "x": 0,
   "y": 1111.0,
   "width": 820,
   "height": 74.0,
   "angle": 0,
   "strokeColor": "#1971c2",
   "backgroundColor": "#e7f5ff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 311583110,
   "version": 1,
   "versionNonce": 1033535610,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "dEPtV3H2"
    },
    {
     "type": "arrow",
     "id": "KS9JfQyG"
    }
   ],
   "updated": 1793400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "dEPtV3H2",
   "type": "text",
   "x": 12,
   "y": 1123.0,
   "width": 796,
   "height": 50.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 663343194,
   "version": 1,
   "versionNonce": 1572745252,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "Done: show the dashboard\nthe user is logged in, even if the email failed",
   "originalText": "Done: show the dashboard\nthe user is logged in, even if the email failed",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "6eJcHbeW",
   "baseline": 18,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "KS9JfQyG",
   "type": "arrow",
   "x": 410.0,
   "y": 1041.0,
   "width": 0.0,
   "height": 70.0,
   "angle": 0,
   "strokeColor": "#495057",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1710500231,
   "version": 1,
   "versionNonce": 2092769115,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     0.0,
     70.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "24KMKgqx",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "6eJcHbeW",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "Lt6QLwdi",
   "type": "text",
   "x": 418.0,
   "y": 1074.0,
   "width": 33.6,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#495057",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1734349672,
   "version": 1,
   "versionNonce": 1456492750,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1793400000000,
   "link": null,
   "locked": false,
   "text": "yes",
   "originalText": "yes",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "baseline": 18,
   "lineHeight": 1.25,
   "autoResize": true
  }
 ],
 "appState": {
  "gridSize": null,
  "viewBackgroundColor": "#ffffff"
 },
 "files": {}
}
```
%%