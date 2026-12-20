PROGRAM main
  VAR
    a : BOOL AT %IX0.0;
    q0 : BOOL AT %QX0.0;
    q1 : BOOL AT %QX0.1;
    q2 : BOOL AT %QX0.2;
    q3 : BOOL AT %QX0.3;
    q4 : BOOL AT %QX0.4;
    st_exec_last : UINT AT %IW0;
    st_exec_max : UINT AT %IW1;
    st_int_min : UINT AT %IW2;
    st_int_max : UINT AT %IW3;
    st_late : UINT AT %IW4;
    st_scans : UINT AT %IW5;
    st_exec_avg : UINT AT %IW6;
    TON0 : TON;
    CTU0 : CTU;
    TBLINK_A : TON;
    TBLINK_B : TON;
    blink : BOOL;
    blink_b : BOOL;
    r_never : BOOL;
    cv_basis : INT;
  END_VAR
  VAR_INPUT
  END_VAR

{
  "name": "main",
  "rungs": [
    {
      "id": "rung_main_0",
      "comment": "",
      "defaultBounds": [
        300,
        100
      ],
      "reactFlowViewport": [
        900,
        160
      ],
      "nodes": [
        {
          "id": "left-rail-rung_main_0",
          "type": "powerRail",
          "position": {
            "x": 0,
            "y": 30
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 3,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "left-rail",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 3,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "left-rail",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "outputConnector": {
              "glbPosition": {
                "x": 3,
                "y": 50
              },
              "relPosition": {
                "x": 3,
                "y": 20
              },
              "id": "left-rail",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "left",
            "numericId": "1001"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          }
        },
        {
          "id": "right-rail-rung_main_0",
          "type": "powerRail",
          "position": {
            "x": 340,
            "y": 30
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 343,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "right-rail",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 343,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "right-rail",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [],
            "inputConnector": {
              "glbPosition": {
                "x": 343,
                "y": 50
              },
              "relPosition": {
                "x": 3,
                "y": 20
              },
              "id": "right-rail",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "variant": "right",
            "numericId": "1002"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          }
        },
        {
          "id": "CONTACT_rung_main_0_2",
          "type": "contact",
          "position": {
            "x": 110,
            "y": 38
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 110,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 134,
                  "y": 50
                },
                "relPosition": {
                  "x": 24,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 110,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 134,
                  "y": 50
                },
                "relPosition": {
                  "x": 24,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 110,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 12
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 134,
                "y": 50
              },
              "relPosition": {
                "x": 24,
                "y": 12
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "negated",
            "numericId": "1015",
            "executionOrder": 0,
            "variable": {
              "name": "a",
              "type": {
                "definition": "base-type",
                "value": "BOOL"
              }
            }
          },
          "width": 24,
          "height": 24,
          "measured": {
            "width": 24,
            "height": 24
          }
        },
        {
          "id": "COIL_rung_main_0_3",
          "type": "coil",
          "position": {
            "x": 220,
            "y": 38
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 220,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 248,
                  "y": 50
                },
                "relPosition": {
                  "x": 28,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 220,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 248,
                  "y": 50
                },
                "relPosition": {
                  "x": 28,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 220,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 12
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 248,
                "y": 50
              },
              "relPosition": {
                "x": 28,
                "y": 12
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "default",
            "numericId": "1016",
            "executionOrder": 0,
            "variable": {
              "name": "q1",
              "type": {
                "definition": "base-type",
                "value": "BOOL"
              }
            }
          },
          "width": 28,
          "height": 24,
          "measured": {
            "width": 28,
            "height": 24
          }
        }
      ],
      "edges": [
        {
          "id": "e_left-rail-rung_main_0_CONTACT_rung_main_0_2_left-rail_input",
          "source": "left-rail-rung_main_0",
          "sourceHandle": "left-rail",
          "target": "CONTACT_rung_main_0_2",
          "targetHandle": "input"
        },
        {
          "id": "e_CONTACT_rung_main_0_2_COIL_rung_main_0_3_output_input",
          "source": "CONTACT_rung_main_0_2",
          "sourceHandle": "output",
          "target": "COIL_rung_main_0_3",
          "targetHandle": "input"
        },
        {
          "id": "e_COIL_rung_main_0_3_right-rail-rung_main_0_output_right-rail",
          "source": "COIL_rung_main_0_3",
          "sourceHandle": "output",
          "target": "right-rail-rung_main_0",
          "targetHandle": "right-rail"
        }
      ],
      "selectedNodes": [],
      "handleBranches": []
    },
    {
      "id": "rung_main_1",
      "comment": "",
      "defaultBounds": [
        300,
        100
      ],
      "reactFlowViewport": [
        900,
        160
      ],
      "nodes": [
        {
          "id": "left-rail-rung_main_1",
          "type": "powerRail",
          "position": {
            "x": 0,
            "y": 30
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 3,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "left-rail",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 3,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "left-rail",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "outputConnector": {
              "glbPosition": {
                "x": 3,
                "y": 50
              },
              "relPosition": {
                "x": 3,
                "y": 20
              },
              "id": "left-rail",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "left",
            "numericId": "1003"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          }
        },
        {
          "id": "right-rail-rung_main_1",
          "type": "powerRail",
          "position": {
            "x": 636,
            "y": 30
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 639,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "right-rail",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 639,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "right-rail",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [],
            "inputConnector": {
              "glbPosition": {
                "x": 639,
                "y": 50
              },
              "relPosition": {
                "x": 3,
                "y": 20
              },
              "id": "right-rail",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "variant": "right",
            "numericId": "1004"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          }
        },
        {
          "id": "CONTACT_rung_main_1_2",
          "type": "contact",
          "position": {
            "x": 110,
            "y": 38
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 110,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 134,
                  "y": 50
                },
                "relPosition": {
                  "x": 24,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 110,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 134,
                  "y": 50
                },
                "relPosition": {
                  "x": 24,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 110,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 12
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 134,
                "y": 50
              },
              "relPosition": {
                "x": 24,
                "y": 12
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "default",
            "numericId": "1017",
            "executionOrder": 0,
            "variable": {
              "name": "a",
              "type": {
                "definition": "base-type",
                "value": "BOOL"
              }
            }
          },
          "width": 24,
          "height": 24,
          "measured": {
            "width": 24,
            "height": 24
          }
        },
        {
          "id": "BLOCK_rung_main_1_3",
          "type": "block",
          "position": {
            "x": 260,
            "y": 14
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 260,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 36
                },
                "id": "IN",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 260,
                  "y": 90
                },
                "relPosition": {
                  "x": 0,
                  "y": 76
                },
                "id": "PT",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 326,
                  "y": 50
                },
                "relPosition": {
                  "x": 66,
                  "y": 36
                },
                "id": "Q",
                "position": "right",
                "type": "source",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 326,
                  "y": 90
                },
                "relPosition": {
                  "x": 66,
                  "y": 76
                },
                "id": "ET",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 260,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 36
                },
                "id": "IN",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 260,
                  "y": 90
                },
                "relPosition": {
                  "x": 0,
                  "y": 76
                },
                "id": "PT",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 326,
                  "y": 50
                },
                "relPosition": {
                  "x": 66,
                  "y": 36
                },
                "id": "Q",
                "position": "right",
                "type": "source",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 326,
                  "y": 90
                },
                "relPosition": {
                  "x": 66,
                  "y": 76
                },
                "id": "ET",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 260,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 36
              },
              "id": "IN",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 326,
                "y": 50
              },
              "relPosition": {
                "x": 66,
                "y": 36
              },
              "id": "Q",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "numericId": "1018",
            "executionOrder": 0,
            "executionControl": false,
            "lockExecutionControl": false,
            "connectedVariables": [
              {
                "handleId": "PT",
                "type": "input",
                "variable": {
                  "name": "T#2s"
                }
              },
              {
                "handleId": "ET",
                "type": "output",
                "variable": {
                  "name": ""
                }
              }
            ],
            "variant": {
              "name": "TON",
              "type": "function-block",
              "variables": [
                {
                  "name": "IN",
                  "class": "input",
                  "type": {
                    "definition": "base-type",
                    "value": "BOOL"
                  }
                },
                {
                  "name": "PT",
                  "class": "input",
                  "type": {
                    "definition": "base-type",
                    "value": "TIME"
                  }
                },
                {
                  "name": "Q",
                  "class": "output",
                  "type": {
                    "definition": "base-type",
                    "value": "BOOL"
                  }
                },
                {
                  "name": "ET",
                  "class": "output",
                  "type": {
                    "definition": "base-type",
                    "value": "TIME"
                  }
                }
              ]
            },
            "variable": {
              "name": "TON0",
              "type": {
                "definition": "derived",
                "value": "TON"
              }
            }
          },
          "width": 66,
          "height": 100,
          "measured": {
            "width": 66,
            "height": 100
          }
        },
        {
          "id": "VARIABLE_rung_main_1_4",
          "type": "variable",
          "position": {
            "x": 150,
            "y": 74
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 230,
                  "y": 90
                },
                "relPosition": {
                  "x": 80,
                  "y": 16
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 230,
                  "y": 90
                },
                "relPosition": {
                  "x": 80,
                  "y": 16
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "outputConnector": {
              "glbPosition": {
                "x": 230,
                "y": 90
              },
              "relPosition": {
                "x": 80,
                "y": 16
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "numericId": "1019",
            "variable": {
              "name": "T#2s"
            },
            "executionOrder": 0,
            "variant": "input",
            "block": {
              "id": "BLOCK_rung_main_1_3",
              "handleId": "PT",
              "variableType": {
                "name": "PT",
                "class": "input",
                "type": {
                  "definition": "base-type",
                  "value": "TIME"
                }
              }
            }
          },
          "width": 80,
          "height": 32,
          "measured": {
            "width": 80,
            "height": 32
          }
        },
        {
          "id": "COIL_rung_main_1_5",
          "type": "coil",
          "position": {
            "x": 516,
            "y": 38
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 516,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 544,
                  "y": 50
                },
                "relPosition": {
                  "x": 28,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 516,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 544,
                  "y": 50
                },
                "relPosition": {
                  "x": 28,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 516,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 12
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 544,
                "y": 50
              },
              "relPosition": {
                "x": 28,
                "y": 12
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "default",
            "numericId": "1020",
            "executionOrder": 0,
            "variable": {
              "name": "q0",
              "type": {
                "definition": "base-type",
                "value": "BOOL"
              }
            }
          },
          "width": 28,
          "height": 24,
          "measured": {
            "width": 28,
            "height": 24
          }
        },
        {
          "id": "VARIABLE_rung_main_1_6",
          "type": "variable",
          "position": {
            "x": 356,
            "y": 74
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 356,
                  "y": 90
                },
                "relPosition": {
                  "x": 0,
                  "y": 16
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 356,
                  "y": 90
                },
                "relPosition": {
                  "x": 0,
                  "y": 16
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [],
            "inputConnector": {
              "glbPosition": {
                "x": 356,
                "y": 90
              },
              "relPosition": {
                "x": 0,
                "y": 16
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "numericId": "1021",
            "variable": {
              "name": ""
            },
            "executionOrder": 0,
            "variant": "output",
            "block": {
              "id": "BLOCK_rung_main_1_3",
              "handleId": "ET",
              "variableType": {
                "name": "ET",
                "class": "output",
                "type": {
                  "definition": "base-type",
                  "value": "TIME"
                }
              }
            }
          },
          "width": 80,
          "height": 32,
          "measured": {
            "width": 80,
            "height": 32
          }
        }
      ],
      "edges": [
        {
          "id": "e_left-rail-rung_main_1_CONTACT_rung_main_1_2_left-rail_input",
          "source": "left-rail-rung_main_1",
          "sourceHandle": "left-rail",
          "target": "CONTACT_rung_main_1_2",
          "targetHandle": "input"
        },
        {
          "id": "e_VARIABLE_rung_main_1_4_BLOCK_rung_main_1_3_output_PT",
          "source": "VARIABLE_rung_main_1_4",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_1_3",
          "targetHandle": "PT"
        },
        {
          "id": "e_CONTACT_rung_main_1_2_BLOCK_rung_main_1_3_output_IN",
          "source": "CONTACT_rung_main_1_2",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_1_3",
          "targetHandle": "IN"
        },
        {
          "id": "e_BLOCK_rung_main_1_3_COIL_rung_main_1_5_Q_input",
          "source": "BLOCK_rung_main_1_3",
          "sourceHandle": "Q",
          "target": "COIL_rung_main_1_5",
          "targetHandle": "input"
        },
        {
          "id": "e_COIL_rung_main_1_5_right-rail-rung_main_1_output_right-rail",
          "source": "COIL_rung_main_1_5",
          "sourceHandle": "output",
          "target": "right-rail-rung_main_1",
          "targetHandle": "right-rail"
        },
        {
          "id": "e_BLOCK_rung_main_1_3_VARIABLE_rung_main_1_6_ET_input",
          "source": "BLOCK_rung_main_1_3",
          "sourceHandle": "ET",
          "target": "VARIABLE_rung_main_1_6",
          "targetHandle": "input"
        }
      ],
      "selectedNodes": [],
      "handleBranches": []
    },
    {
      "id": "rung_main_2",
      "comment": "",
      "defaultBounds": [
        300,
        100
      ],
      "reactFlowViewport": [
        900,
        160
      ],
      "nodes": [
        {
          "id": "left-rail-rung_main_2",
          "type": "powerRail",
          "position": {
            "x": 0,
            "y": 30
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 3,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "left-rail",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 3,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "left-rail",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "outputConnector": {
              "glbPosition": {
                "x": 3,
                "y": 50
              },
              "relPosition": {
                "x": 3,
                "y": 20
              },
              "id": "left-rail",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "left",
            "numericId": "1005"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          }
        },
        {
          "id": "right-rail-rung_main_2",
          "type": "powerRail",
          "position": {
            "x": 636,
            "y": 30
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 639,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "right-rail",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 639,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "right-rail",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [],
            "inputConnector": {
              "glbPosition": {
                "x": 639,
                "y": 50
              },
              "relPosition": {
                "x": 3,
                "y": 20
              },
              "id": "right-rail",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "variant": "right",
            "numericId": "1006"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          }
        },
        {
          "id": "CONTACT_rung_main_2_2",
          "type": "contact",
          "position": {
            "x": 110,
            "y": 38
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 110,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 134,
                  "y": 50
                },
                "relPosition": {
                  "x": 24,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 110,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 134,
                  "y": 50
                },
                "relPosition": {
                  "x": 24,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 110,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 12
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 134,
                "y": 50
              },
              "relPosition": {
                "x": 24,
                "y": 12
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "default",
            "numericId": "1022",
            "executionOrder": 0,
            "variable": {
              "name": "a",
              "type": {
                "definition": "base-type",
                "value": "BOOL"
              }
            }
          },
          "width": 24,
          "height": 24,
          "measured": {
            "width": 24,
            "height": 24
          }
        },
        {
          "id": "BLOCK_rung_main_2_3",
          "type": "block",
          "position": {
            "x": 260,
            "y": 14
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 260,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 36
                },
                "id": "CU",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 260,
                  "y": 90
                },
                "relPosition": {
                  "x": 0,
                  "y": 76
                },
                "id": "R",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 260,
                  "y": 130
                },
                "relPosition": {
                  "x": 0,
                  "y": 116
                },
                "id": "PV",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 326,
                  "y": 50
                },
                "relPosition": {
                  "x": 66,
                  "y": 36
                },
                "id": "Q",
                "position": "right",
                "type": "source",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 326,
                  "y": 90
                },
                "relPosition": {
                  "x": 66,
                  "y": 76
                },
                "id": "CV",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 260,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 36
                },
                "id": "CU",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 260,
                  "y": 90
                },
                "relPosition": {
                  "x": 0,
                  "y": 76
                },
                "id": "R",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 260,
                  "y": 130
                },
                "relPosition": {
                  "x": 0,
                  "y": 116
                },
                "id": "PV",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 326,
                  "y": 50
                },
                "relPosition": {
                  "x": 66,
                  "y": 36
                },
                "id": "Q",
                "position": "right",
                "type": "source",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 326,
                  "y": 90
                },
                "relPosition": {
                  "x": 66,
                  "y": 76
                },
                "id": "CV",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 260,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 36
              },
              "id": "CU",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 326,
                "y": 50
              },
              "relPosition": {
                "x": 66,
                "y": 36
              },
              "id": "Q",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "numericId": "1023",
            "executionOrder": 0,
            "executionControl": false,
            "lockExecutionControl": false,
            "connectedVariables": [
              {
                "handleId": "R",
                "type": "input",
                "variable": {
                  "name": "r_never"
                }
              },
              {
                "handleId": "PV",
                "type": "input",
                "variable": {
                  "name": "3"
                }
              },
              {
                "handleId": "CV",
                "type": "output",
                "variable": {
                  "name": "cv_basis"
                }
              }
            ],
            "variant": {
              "name": "CTU",
              "type": "function-block",
              "variables": [
                {
                  "name": "CU",
                  "class": "input",
                  "type": {
                    "definition": "base-type",
                    "value": "BOOL"
                  }
                },
                {
                  "name": "R",
                  "class": "input",
                  "type": {
                    "definition": "base-type",
                    "value": "BOOL"
                  }
                },
                {
                  "name": "PV",
                  "class": "input",
                  "type": {
                    "definition": "base-type",
                    "value": "INT"
                  }
                },
                {
                  "name": "Q",
                  "class": "output",
                  "type": {
                    "definition": "base-type",
                    "value": "BOOL"
                  }
                },
                {
                  "name": "CV",
                  "class": "output",
                  "type": {
                    "definition": "base-type",
                    "value": "INT"
                  }
                }
              ]
            },
            "variable": {
              "name": "CTU0",
              "type": {
                "definition": "derived",
                "value": "CTU"
              }
            }
          },
          "width": 66,
          "height": 140,
          "measured": {
            "width": 66,
            "height": 140
          }
        },
        {
          "id": "VARIABLE_rung_main_2_4",
          "type": "variable",
          "position": {
            "x": 150,
            "y": 74
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 230,
                  "y": 90
                },
                "relPosition": {
                  "x": 80,
                  "y": 16
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 230,
                  "y": 90
                },
                "relPosition": {
                  "x": 80,
                  "y": 16
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "outputConnector": {
              "glbPosition": {
                "x": 230,
                "y": 90
              },
              "relPosition": {
                "x": 80,
                "y": 16
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "numericId": "1024",
            "variable": {
              "name": "r_never"
            },
            "executionOrder": 0,
            "variant": "input",
            "block": {
              "id": "BLOCK_rung_main_2_3",
              "handleId": "R",
              "variableType": {
                "name": "R",
                "class": "input",
                "type": {
                  "definition": "base-type",
                  "value": "BOOL"
                }
              }
            }
          },
          "width": 80,
          "height": 32,
          "measured": {
            "width": 80,
            "height": 32
          }
        },
        {
          "id": "VARIABLE_rung_main_2_5",
          "type": "variable",
          "position": {
            "x": 150,
            "y": 114
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 230,
                  "y": 130
                },
                "relPosition": {
                  "x": 80,
                  "y": 16
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 230,
                  "y": 130
                },
                "relPosition": {
                  "x": 80,
                  "y": 16
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "outputConnector": {
              "glbPosition": {
                "x": 230,
                "y": 130
              },
              "relPosition": {
                "x": 80,
                "y": 16
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "numericId": "1025",
            "variable": {
              "name": "3"
            },
            "executionOrder": 0,
            "variant": "input",
            "block": {
              "id": "BLOCK_rung_main_2_3",
              "handleId": "PV",
              "variableType": {
                "name": "PV",
                "class": "input",
                "type": {
                  "definition": "base-type",
                  "value": "INT"
                }
              }
            }
          },
          "width": 80,
          "height": 32,
          "measured": {
            "width": 80,
            "height": 32
          }
        },
        {
          "id": "COIL_rung_main_2_6",
          "type": "coil",
          "position": {
            "x": 516,
            "y": 38
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 516,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 544,
                  "y": 50
                },
                "relPosition": {
                  "x": 28,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 516,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 544,
                  "y": 50
                },
                "relPosition": {
                  "x": 28,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 516,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 12
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 544,
                "y": 50
              },
              "relPosition": {
                "x": 28,
                "y": 12
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "default",
            "numericId": "1026",
            "executionOrder": 0,
            "variable": {
              "name": "q2",
              "type": {
                "definition": "base-type",
                "value": "BOOL"
              }
            }
          },
          "width": 28,
          "height": 24,
          "measured": {
            "width": 28,
            "height": 24
          }
        },
        {
          "id": "VARIABLE_rung_main_2_7",
          "type": "variable",
          "position": {
            "x": 356,
            "y": 74
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 356,
                  "y": 90
                },
                "relPosition": {
                  "x": 0,
                  "y": 16
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 356,
                  "y": 90
                },
                "relPosition": {
                  "x": 0,
                  "y": 16
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [],
            "inputConnector": {
              "glbPosition": {
                "x": 356,
                "y": 90
              },
              "relPosition": {
                "x": 0,
                "y": 16
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "numericId": "1027",
            "variable": {
              "name": "cv_basis"
            },
            "executionOrder": 0,
            "variant": "output",
            "block": {
              "id": "BLOCK_rung_main_2_3",
              "handleId": "CV",
              "variableType": {
                "name": "CV",
                "class": "output",
                "type": {
                  "definition": "base-type",
                  "value": "INT"
                }
              }
            }
          },
          "width": 80,
          "height": 32,
          "measured": {
            "width": 80,
            "height": 32
          }
        }
      ],
      "edges": [
        {
          "id": "e_left-rail-rung_main_2_CONTACT_rung_main_2_2_left-rail_input",
          "source": "left-rail-rung_main_2",
          "sourceHandle": "left-rail",
          "target": "CONTACT_rung_main_2_2",
          "targetHandle": "input"
        },
        {
          "id": "e_VARIABLE_rung_main_2_4_BLOCK_rung_main_2_3_output_R",
          "source": "VARIABLE_rung_main_2_4",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_2_3",
          "targetHandle": "R"
        },
        {
          "id": "e_VARIABLE_rung_main_2_5_BLOCK_rung_main_2_3_output_PV",
          "source": "VARIABLE_rung_main_2_5",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_2_3",
          "targetHandle": "PV"
        },
        {
          "id": "e_CONTACT_rung_main_2_2_BLOCK_rung_main_2_3_output_CU",
          "source": "CONTACT_rung_main_2_2",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_2_3",
          "targetHandle": "CU"
        },
        {
          "id": "e_BLOCK_rung_main_2_3_COIL_rung_main_2_6_Q_input",
          "source": "BLOCK_rung_main_2_3",
          "sourceHandle": "Q",
          "target": "COIL_rung_main_2_6",
          "targetHandle": "input"
        },
        {
          "id": "e_COIL_rung_main_2_6_right-rail-rung_main_2_output_right-rail",
          "source": "COIL_rung_main_2_6",
          "sourceHandle": "output",
          "target": "right-rail-rung_main_2",
          "targetHandle": "right-rail"
        },
        {
          "id": "e_BLOCK_rung_main_2_3_VARIABLE_rung_main_2_7_CV_input",
          "source": "BLOCK_rung_main_2_3",
          "sourceHandle": "CV",
          "target": "VARIABLE_rung_main_2_7",
          "targetHandle": "input"
        }
      ],
      "selectedNodes": [],
      "handleBranches": []
    },
    {
      "id": "rung_main_3",
      "comment": "",
      "defaultBounds": [
        300,
        100
      ],
      "reactFlowViewport": [
        900,
        160
      ],
      "nodes": [
        {
          "id": "left-rail-rung_main_3",
          "type": "powerRail",
          "position": {
            "x": 0,
            "y": 30
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 3,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "left-rail",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 3,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "left-rail",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "outputConnector": {
              "glbPosition": {
                "x": 3,
                "y": 50
              },
              "relPosition": {
                "x": 3,
                "y": 20
              },
              "id": "left-rail",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "left",
            "numericId": "1007"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          }
        },
        {
          "id": "right-rail-rung_main_3",
          "type": "powerRail",
          "position": {
            "x": 636,
            "y": 30
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 639,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "right-rail",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 639,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "right-rail",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [],
            "inputConnector": {
              "glbPosition": {
                "x": 639,
                "y": 50
              },
              "relPosition": {
                "x": 3,
                "y": 20
              },
              "id": "right-rail",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "variant": "right",
            "numericId": "1008"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          }
        },
        {
          "id": "CONTACT_rung_main_3_2",
          "type": "contact",
          "position": {
            "x": 110,
            "y": 38
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 110,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 134,
                  "y": 50
                },
                "relPosition": {
                  "x": 24,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 110,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 134,
                  "y": 50
                },
                "relPosition": {
                  "x": 24,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 110,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 12
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 134,
                "y": 50
              },
              "relPosition": {
                "x": 24,
                "y": 12
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "negated",
            "numericId": "1028",
            "executionOrder": 0,
            "variable": {
              "name": "blink_b",
              "type": {
                "definition": "base-type",
                "value": "BOOL"
              }
            }
          },
          "width": 24,
          "height": 24,
          "measured": {
            "width": 24,
            "height": 24
          }
        },
        {
          "id": "BLOCK_rung_main_3_3",
          "type": "block",
          "position": {
            "x": 260,
            "y": 14
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 260,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 36
                },
                "id": "IN",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 260,
                  "y": 90
                },
                "relPosition": {
                  "x": 0,
                  "y": 76
                },
                "id": "PT",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 326,
                  "y": 50
                },
                "relPosition": {
                  "x": 66,
                  "y": 36
                },
                "id": "Q",
                "position": "right",
                "type": "source",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 326,
                  "y": 90
                },
                "relPosition": {
                  "x": 66,
                  "y": 76
                },
                "id": "ET",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 260,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 36
                },
                "id": "IN",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 260,
                  "y": 90
                },
                "relPosition": {
                  "x": 0,
                  "y": 76
                },
                "id": "PT",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 326,
                  "y": 50
                },
                "relPosition": {
                  "x": 66,
                  "y": 36
                },
                "id": "Q",
                "position": "right",
                "type": "source",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 326,
                  "y": 90
                },
                "relPosition": {
                  "x": 66,
                  "y": 76
                },
                "id": "ET",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 260,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 36
              },
              "id": "IN",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 326,
                "y": 50
              },
              "relPosition": {
                "x": 66,
                "y": 36
              },
              "id": "Q",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "numericId": "1029",
            "executionOrder": 0,
            "executionControl": false,
            "lockExecutionControl": false,
            "connectedVariables": [
              {
                "handleId": "PT",
                "type": "input",
                "variable": {
                  "name": "T#480ms"
                }
              },
              {
                "handleId": "ET",
                "type": "output",
                "variable": {
                  "name": ""
                }
              }
            ],
            "variant": {
              "name": "TON",
              "type": "function-block",
              "variables": [
                {
                  "name": "IN",
                  "class": "input",
                  "type": {
                    "definition": "base-type",
                    "value": "BOOL"
                  }
                },
                {
                  "name": "PT",
                  "class": "input",
                  "type": {
                    "definition": "base-type",
                    "value": "TIME"
                  }
                },
                {
                  "name": "Q",
                  "class": "output",
                  "type": {
                    "definition": "base-type",
                    "value": "BOOL"
                  }
                },
                {
                  "name": "ET",
                  "class": "output",
                  "type": {
                    "definition": "base-type",
                    "value": "TIME"
                  }
                }
              ]
            },
            "variable": {
              "name": "TBLINK_A",
              "type": {
                "definition": "derived",
                "value": "TON"
              }
            }
          },
          "width": 66,
          "height": 100,
          "measured": {
            "width": 66,
            "height": 100
          }
        },
        {
          "id": "VARIABLE_rung_main_3_4",
          "type": "variable",
          "position": {
            "x": 150,
            "y": 74
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 230,
                  "y": 90
                },
                "relPosition": {
                  "x": 80,
                  "y": 16
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 230,
                  "y": 90
                },
                "relPosition": {
                  "x": 80,
                  "y": 16
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "outputConnector": {
              "glbPosition": {
                "x": 230,
                "y": 90
              },
              "relPosition": {
                "x": 80,
                "y": 16
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "numericId": "1030",
            "variable": {
              "name": "T#480ms"
            },
            "executionOrder": 0,
            "variant": "input",
            "block": {
              "id": "BLOCK_rung_main_3_3",
              "handleId": "PT",
              "variableType": {
                "name": "PT",
                "class": "input",
                "type": {
                  "definition": "base-type",
                  "value": "TIME"
                }
              }
            }
          },
          "width": 80,
          "height": 32,
          "measured": {
            "width": 80,
            "height": 32
          }
        },
        {
          "id": "COIL_rung_main_3_5",
          "type": "coil",
          "position": {
            "x": 516,
            "y": 38
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 516,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 544,
                  "y": 50
                },
                "relPosition": {
                  "x": 28,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 516,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 544,
                  "y": 50
                },
                "relPosition": {
                  "x": 28,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 516,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 12
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 544,
                "y": 50
              },
              "relPosition": {
                "x": 28,
                "y": 12
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "default",
            "numericId": "1031",
            "executionOrder": 0,
            "variable": {
              "name": "blink",
              "type": {
                "definition": "base-type",
                "value": "BOOL"
              }
            }
          },
          "width": 28,
          "height": 24,
          "measured": {
            "width": 28,
            "height": 24
          }
        },
        {
          "id": "VARIABLE_rung_main_3_6",
          "type": "variable",
          "position": {
            "x": 356,
            "y": 74
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 356,
                  "y": 90
                },
                "relPosition": {
                  "x": 0,
                  "y": 16
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 356,
                  "y": 90
                },
                "relPosition": {
                  "x": 0,
                  "y": 16
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [],
            "inputConnector": {
              "glbPosition": {
                "x": 356,
                "y": 90
              },
              "relPosition": {
                "x": 0,
                "y": 16
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "numericId": "1032",
            "variable": {
              "name": ""
            },
            "executionOrder": 0,
            "variant": "output",
            "block": {
              "id": "BLOCK_rung_main_3_3",
              "handleId": "ET",
              "variableType": {
                "name": "ET",
                "class": "output",
                "type": {
                  "definition": "base-type",
                  "value": "TIME"
                }
              }
            }
          },
          "width": 80,
          "height": 32,
          "measured": {
            "width": 80,
            "height": 32
          }
        }
      ],
      "edges": [
        {
          "id": "e_left-rail-rung_main_3_CONTACT_rung_main_3_2_left-rail_input",
          "source": "left-rail-rung_main_3",
          "sourceHandle": "left-rail",
          "target": "CONTACT_rung_main_3_2",
          "targetHandle": "input"
        },
        {
          "id": "e_VARIABLE_rung_main_3_4_BLOCK_rung_main_3_3_output_PT",
          "source": "VARIABLE_rung_main_3_4",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_3_3",
          "targetHandle": "PT"
        },
        {
          "id": "e_CONTACT_rung_main_3_2_BLOCK_rung_main_3_3_output_IN",
          "source": "CONTACT_rung_main_3_2",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_3_3",
          "targetHandle": "IN"
        },
        {
          "id": "e_BLOCK_rung_main_3_3_COIL_rung_main_3_5_Q_input",
          "source": "BLOCK_rung_main_3_3",
          "sourceHandle": "Q",
          "target": "COIL_rung_main_3_5",
          "targetHandle": "input"
        },
        {
          "id": "e_COIL_rung_main_3_5_right-rail-rung_main_3_output_right-rail",
          "source": "COIL_rung_main_3_5",
          "sourceHandle": "output",
          "target": "right-rail-rung_main_3",
          "targetHandle": "right-rail"
        },
        {
          "id": "e_BLOCK_rung_main_3_3_VARIABLE_rung_main_3_6_ET_input",
          "source": "BLOCK_rung_main_3_3",
          "sourceHandle": "ET",
          "target": "VARIABLE_rung_main_3_6",
          "targetHandle": "input"
        }
      ],
      "selectedNodes": [],
      "handleBranches": []
    },
    {
      "id": "rung_main_4",
      "comment": "",
      "defaultBounds": [
        300,
        100
      ],
      "reactFlowViewport": [
        900,
        160
      ],
      "nodes": [
        {
          "id": "left-rail-rung_main_4",
          "type": "powerRail",
          "position": {
            "x": 0,
            "y": 30
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 3,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "left-rail",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 3,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "left-rail",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "outputConnector": {
              "glbPosition": {
                "x": 3,
                "y": 50
              },
              "relPosition": {
                "x": 3,
                "y": 20
              },
              "id": "left-rail",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "left",
            "numericId": "1009"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          }
        },
        {
          "id": "right-rail-rung_main_4",
          "type": "powerRail",
          "position": {
            "x": 636,
            "y": 30
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 639,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "right-rail",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 639,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "right-rail",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [],
            "inputConnector": {
              "glbPosition": {
                "x": 639,
                "y": 50
              },
              "relPosition": {
                "x": 3,
                "y": 20
              },
              "id": "right-rail",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "variant": "right",
            "numericId": "1010"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          }
        },
        {
          "id": "CONTACT_rung_main_4_2",
          "type": "contact",
          "position": {
            "x": 110,
            "y": 38
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 110,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 134,
                  "y": 50
                },
                "relPosition": {
                  "x": 24,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 110,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 134,
                  "y": 50
                },
                "relPosition": {
                  "x": 24,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 110,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 12
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 134,
                "y": 50
              },
              "relPosition": {
                "x": 24,
                "y": 12
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "default",
            "numericId": "1033",
            "executionOrder": 0,
            "variable": {
              "name": "blink",
              "type": {
                "definition": "base-type",
                "value": "BOOL"
              }
            }
          },
          "width": 24,
          "height": 24,
          "measured": {
            "width": 24,
            "height": 24
          }
        },
        {
          "id": "BLOCK_rung_main_4_3",
          "type": "block",
          "position": {
            "x": 260,
            "y": 14
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 260,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 36
                },
                "id": "IN",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 260,
                  "y": 90
                },
                "relPosition": {
                  "x": 0,
                  "y": 76
                },
                "id": "PT",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 326,
                  "y": 50
                },
                "relPosition": {
                  "x": 66,
                  "y": 36
                },
                "id": "Q",
                "position": "right",
                "type": "source",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 326,
                  "y": 90
                },
                "relPosition": {
                  "x": 66,
                  "y": 76
                },
                "id": "ET",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 260,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 36
                },
                "id": "IN",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 260,
                  "y": 90
                },
                "relPosition": {
                  "x": 0,
                  "y": 76
                },
                "id": "PT",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 326,
                  "y": 50
                },
                "relPosition": {
                  "x": 66,
                  "y": 36
                },
                "id": "Q",
                "position": "right",
                "type": "source",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 326,
                  "y": 90
                },
                "relPosition": {
                  "x": 66,
                  "y": 76
                },
                "id": "ET",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 260,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 36
              },
              "id": "IN",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 326,
                "y": 50
              },
              "relPosition": {
                "x": 66,
                "y": 36
              },
              "id": "Q",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "numericId": "1034",
            "executionOrder": 0,
            "executionControl": false,
            "lockExecutionControl": false,
            "connectedVariables": [
              {
                "handleId": "PT",
                "type": "input",
                "variable": {
                  "name": "T#480ms"
                }
              },
              {
                "handleId": "ET",
                "type": "output",
                "variable": {
                  "name": ""
                }
              }
            ],
            "variant": {
              "name": "TON",
              "type": "function-block",
              "variables": [
                {
                  "name": "IN",
                  "class": "input",
                  "type": {
                    "definition": "base-type",
                    "value": "BOOL"
                  }
                },
                {
                  "name": "PT",
                  "class": "input",
                  "type": {
                    "definition": "base-type",
                    "value": "TIME"
                  }
                },
                {
                  "name": "Q",
                  "class": "output",
                  "type": {
                    "definition": "base-type",
                    "value": "BOOL"
                  }
                },
                {
                  "name": "ET",
                  "class": "output",
                  "type": {
                    "definition": "base-type",
                    "value": "TIME"
                  }
                }
              ]
            },
            "variable": {
              "name": "TBLINK_B",
              "type": {
                "definition": "derived",
                "value": "TON"
              }
            }
          },
          "width": 66,
          "height": 100,
          "measured": {
            "width": 66,
            "height": 100
          }
        },
        {
          "id": "VARIABLE_rung_main_4_4",
          "type": "variable",
          "position": {
            "x": 150,
            "y": 74
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 230,
                  "y": 90
                },
                "relPosition": {
                  "x": 80,
                  "y": 16
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 230,
                  "y": 90
                },
                "relPosition": {
                  "x": 80,
                  "y": 16
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "outputConnector": {
              "glbPosition": {
                "x": 230,
                "y": 90
              },
              "relPosition": {
                "x": 80,
                "y": 16
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "numericId": "1035",
            "variable": {
              "name": "T#480ms"
            },
            "executionOrder": 0,
            "variant": "input",
            "block": {
              "id": "BLOCK_rung_main_4_3",
              "handleId": "PT",
              "variableType": {
                "name": "PT",
                "class": "input",
                "type": {
                  "definition": "base-type",
                  "value": "TIME"
                }
              }
            }
          },
          "width": 80,
          "height": 32,
          "measured": {
            "width": 80,
            "height": 32
          }
        },
        {
          "id": "COIL_rung_main_4_5",
          "type": "coil",
          "position": {
            "x": 516,
            "y": 38
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 516,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 544,
                  "y": 50
                },
                "relPosition": {
                  "x": 28,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 516,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 544,
                  "y": 50
                },
                "relPosition": {
                  "x": 28,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 516,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 12
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 544,
                "y": 50
              },
              "relPosition": {
                "x": 28,
                "y": 12
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "default",
            "numericId": "1036",
            "executionOrder": 0,
            "variable": {
              "name": "blink_b",
              "type": {
                "definition": "base-type",
                "value": "BOOL"
              }
            }
          },
          "width": 28,
          "height": 24,
          "measured": {
            "width": 28,
            "height": 24
          }
        },
        {
          "id": "VARIABLE_rung_main_4_6",
          "type": "variable",
          "position": {
            "x": 356,
            "y": 74
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 356,
                  "y": 90
                },
                "relPosition": {
                  "x": 0,
                  "y": 16
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 356,
                  "y": 90
                },
                "relPosition": {
                  "x": 0,
                  "y": 16
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [],
            "inputConnector": {
              "glbPosition": {
                "x": 356,
                "y": 90
              },
              "relPosition": {
                "x": 0,
                "y": 16
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "numericId": "1037",
            "variable": {
              "name": ""
            },
            "executionOrder": 0,
            "variant": "output",
            "block": {
              "id": "BLOCK_rung_main_4_3",
              "handleId": "ET",
              "variableType": {
                "name": "ET",
                "class": "output",
                "type": {
                  "definition": "base-type",
                  "value": "TIME"
                }
              }
            }
          },
          "width": 80,
          "height": 32,
          "measured": {
            "width": 80,
            "height": 32
          }
        }
      ],
      "edges": [
        {
          "id": "e_left-rail-rung_main_4_CONTACT_rung_main_4_2_left-rail_input",
          "source": "left-rail-rung_main_4",
          "sourceHandle": "left-rail",
          "target": "CONTACT_rung_main_4_2",
          "targetHandle": "input"
        },
        {
          "id": "e_VARIABLE_rung_main_4_4_BLOCK_rung_main_4_3_output_PT",
          "source": "VARIABLE_rung_main_4_4",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_4_3",
          "targetHandle": "PT"
        },
        {
          "id": "e_CONTACT_rung_main_4_2_BLOCK_rung_main_4_3_output_IN",
          "source": "CONTACT_rung_main_4_2",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_4_3",
          "targetHandle": "IN"
        },
        {
          "id": "e_BLOCK_rung_main_4_3_COIL_rung_main_4_5_Q_input",
          "source": "BLOCK_rung_main_4_3",
          "sourceHandle": "Q",
          "target": "COIL_rung_main_4_5",
          "targetHandle": "input"
        },
        {
          "id": "e_COIL_rung_main_4_5_right-rail-rung_main_4_output_right-rail",
          "source": "COIL_rung_main_4_5",
          "sourceHandle": "output",
          "target": "right-rail-rung_main_4",
          "targetHandle": "right-rail"
        },
        {
          "id": "e_BLOCK_rung_main_4_3_VARIABLE_rung_main_4_6_ET_input",
          "source": "BLOCK_rung_main_4_3",
          "sourceHandle": "ET",
          "target": "VARIABLE_rung_main_4_6",
          "targetHandle": "input"
        }
      ],
      "selectedNodes": [],
      "handleBranches": []
    },
    {
      "id": "rung_main_5",
      "comment": "",
      "defaultBounds": [
        300,
        100
      ],
      "reactFlowViewport": [
        900,
        160
      ],
      "nodes": [
        {
          "id": "left-rail-rung_main_5",
          "type": "powerRail",
          "position": {
            "x": 0,
            "y": 30
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 3,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "left-rail",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 3,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "left-rail",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "outputConnector": {
              "glbPosition": {
                "x": 3,
                "y": 50
              },
              "relPosition": {
                "x": 3,
                "y": 20
              },
              "id": "left-rail",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "left",
            "numericId": "1011"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          }
        },
        {
          "id": "right-rail-rung_main_5",
          "type": "powerRail",
          "position": {
            "x": 340,
            "y": 30
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 343,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "right-rail",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 343,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "right-rail",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [],
            "inputConnector": {
              "glbPosition": {
                "x": 343,
                "y": 50
              },
              "relPosition": {
                "x": 3,
                "y": 20
              },
              "id": "right-rail",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "variant": "right",
            "numericId": "1012"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          }
        },
        {
          "id": "CONTACT_rung_main_5_2",
          "type": "contact",
          "position": {
            "x": 110,
            "y": 38
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 110,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 134,
                  "y": 50
                },
                "relPosition": {
                  "x": 24,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 110,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 134,
                  "y": 50
                },
                "relPosition": {
                  "x": 24,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 110,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 12
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 134,
                "y": 50
              },
              "relPosition": {
                "x": 24,
                "y": 12
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "default",
            "numericId": "1038",
            "executionOrder": 0,
            "variable": {
              "name": "blink",
              "type": {
                "definition": "base-type",
                "value": "BOOL"
              }
            }
          },
          "width": 24,
          "height": 24,
          "measured": {
            "width": 24,
            "height": 24
          }
        },
        {
          "id": "COIL_rung_main_5_3",
          "type": "coil",
          "position": {
            "x": 220,
            "y": 38
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 220,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 248,
                  "y": 50
                },
                "relPosition": {
                  "x": 28,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 220,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 248,
                  "y": 50
                },
                "relPosition": {
                  "x": 28,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 220,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 12
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 248,
                "y": 50
              },
              "relPosition": {
                "x": 28,
                "y": 12
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "default",
            "numericId": "1039",
            "executionOrder": 0,
            "variable": {
              "name": "q3",
              "type": {
                "definition": "base-type",
                "value": "BOOL"
              }
            }
          },
          "width": 28,
          "height": 24,
          "measured": {
            "width": 28,
            "height": 24
          }
        }
      ],
      "edges": [
        {
          "id": "e_left-rail-rung_main_5_CONTACT_rung_main_5_2_left-rail_input",
          "source": "left-rail-rung_main_5",
          "sourceHandle": "left-rail",
          "target": "CONTACT_rung_main_5_2",
          "targetHandle": "input"
        },
        {
          "id": "e_CONTACT_rung_main_5_2_COIL_rung_main_5_3_output_input",
          "source": "CONTACT_rung_main_5_2",
          "sourceHandle": "output",
          "target": "COIL_rung_main_5_3",
          "targetHandle": "input"
        },
        {
          "id": "e_COIL_rung_main_5_3_right-rail-rung_main_5_output_right-rail",
          "source": "COIL_rung_main_5_3",
          "sourceHandle": "output",
          "target": "right-rail-rung_main_5",
          "targetHandle": "right-rail"
        }
      ],
      "selectedNodes": [],
      "handleBranches": []
    },
    {
      "id": "rung_main_6",
      "comment": "",
      "defaultBounds": [
        300,
        100
      ],
      "reactFlowViewport": [
        900,
        160
      ],
      "nodes": [
        {
          "id": "left-rail-rung_main_6",
          "type": "powerRail",
          "position": {
            "x": 0,
            "y": 30
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 3,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "left-rail",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 3,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "left-rail",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "outputConnector": {
              "glbPosition": {
                "x": 3,
                "y": 50
              },
              "relPosition": {
                "x": 3,
                "y": 20
              },
              "id": "left-rail",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "left",
            "numericId": "1013"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          }
        },
        {
          "id": "right-rail-rung_main_6",
          "type": "powerRail",
          "position": {
            "x": 340,
            "y": 30
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 343,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "right-rail",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 343,
                  "y": 50
                },
                "relPosition": {
                  "x": 3,
                  "y": 20
                },
                "id": "right-rail",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [],
            "inputConnector": {
              "glbPosition": {
                "x": 343,
                "y": 50
              },
              "relPosition": {
                "x": 3,
                "y": 20
              },
              "id": "right-rail",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "variant": "right",
            "numericId": "1014"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          }
        },
        {
          "id": "CONTACT_rung_main_6_2",
          "type": "contact",
          "position": {
            "x": 110,
            "y": 38
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 110,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 134,
                  "y": 50
                },
                "relPosition": {
                  "x": 24,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 110,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 134,
                  "y": 50
                },
                "relPosition": {
                  "x": 24,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 110,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 12
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 134,
                "y": 50
              },
              "relPosition": {
                "x": 24,
                "y": 12
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "default",
            "numericId": "1040",
            "executionOrder": 0,
            "variable": {
              "name": "r_never",
              "type": {
                "definition": "base-type",
                "value": "BOOL"
              }
            }
          },
          "width": 24,
          "height": 24,
          "measured": {
            "width": 24,
            "height": 24
          }
        },
        {
          "id": "COIL_rung_main_6_3",
          "type": "coil",
          "position": {
            "x": 220,
            "y": 38
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 220,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 248,
                  "y": 50
                },
                "relPosition": {
                  "x": 28,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 220,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 12
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 248,
                  "y": 50
                },
                "relPosition": {
                  "x": 28,
                  "y": 12
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 220,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 12
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 248,
                "y": 50
              },
              "relPosition": {
                "x": 28,
                "y": 12
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "variant": "default",
            "numericId": "1041",
            "executionOrder": 0,
            "variable": {
              "name": "q4",
              "type": {
                "definition": "base-type",
                "value": "BOOL"
              }
            }
          },
          "width": 28,
          "height": 24,
          "measured": {
            "width": 28,
            "height": 24
          }
        }
      ],
      "edges": [
        {
          "id": "e_left-rail-rung_main_6_CONTACT_rung_main_6_2_left-rail_input",
          "source": "left-rail-rung_main_6",
          "sourceHandle": "left-rail",
          "target": "CONTACT_rung_main_6_2",
          "targetHandle": "input"
        },
        {
          "id": "e_CONTACT_rung_main_6_2_COIL_rung_main_6_3_output_input",
          "source": "CONTACT_rung_main_6_2",
          "sourceHandle": "output",
          "target": "COIL_rung_main_6_3",
          "targetHandle": "input"
        },
        {
          "id": "e_COIL_rung_main_6_3_right-rail-rung_main_6_output_right-rail",
          "source": "COIL_rung_main_6_3",
          "sourceHandle": "output",
          "target": "right-rail-rung_main_6",
          "targetHandle": "right-rail"
        }
      ],
      "selectedNodes": [],
      "handleBranches": []
    }
  ]
}
END_PROGRAM