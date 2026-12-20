PROGRAM main
  VAR
    a : BOOL AT %IX0.0;
    q0 : BOOL AT %QX0.0;
    q1 : BOOL AT %QX0.1;
    q2 : BOOL AT %QX0.2;
    q3 : BOOL AT %QX0.3;
    TON0 : TON;
    TOF0 : TOF;
    TP0 : TP;
    TBLINK_A : TON;
    TBLINK_B : TON;
    blink : BOOL;
    blink_b : BOOL;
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
        639,
        134
      ],
      "nodes": [
        {
          "id": "left-rail-rung_main_0",
          "type": "powerRail",
          "position": {
            "x": 0,
            "y": 30
          },
          "draggable": false,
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
            "numericId": "1156"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "right-rail-rung_main_0",
          "type": "powerRail",
          "position": {
            "x": 636,
            "y": 30
          },
          "draggable": false,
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
            "numericId": "1157"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "CONTACT_rung_main_0_2",
          "type": "contact",
          "position": {
            "x": 110,
            "y": 38
          },
          "draggable": false,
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
            "numericId": "1168",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "BLOCK_rung_main_0_3",
          "type": "block",
          "position": {
            "x": 260,
            "y": 14
          },
          "draggable": false,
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
            "numericId": "1169",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "VARIABLE_rung_main_0_4",
          "type": "variable",
          "position": {
            "x": 150,
            "y": 74
          },
          "draggable": false,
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
            "numericId": "1170",
            "variable": {
              "name": "T#2s"
            },
            "executionOrder": 0,
            "variant": "input",
            "block": {
              "id": "BLOCK_rung_main_0_3",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "COIL_rung_main_0_5",
          "type": "coil",
          "position": {
            "x": 516,
            "y": 38
          },
          "draggable": false,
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
            "numericId": "1171",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "VARIABLE_rung_main_0_6",
          "type": "variable",
          "position": {
            "x": 356,
            "y": 74
          },
          "draggable": false,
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
            "numericId": "1172",
            "variable": {
              "name": ""
            },
            "executionOrder": 0,
            "variant": "output",
            "block": {
              "id": "BLOCK_rung_main_0_3",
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
          },
          "selected": false,
          "dragging": false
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
          "id": "e_VARIABLE_rung_main_0_4_BLOCK_rung_main_0_3_output_PT",
          "source": "VARIABLE_rung_main_0_4",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_0_3",
          "targetHandle": "PT"
        },
        {
          "id": "e_CONTACT_rung_main_0_2_BLOCK_rung_main_0_3_output_IN",
          "source": "CONTACT_rung_main_0_2",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_0_3",
          "targetHandle": "IN"
        },
        {
          "id": "e_BLOCK_rung_main_0_3_COIL_rung_main_0_5_Q_input",
          "source": "BLOCK_rung_main_0_3",
          "sourceHandle": "Q",
          "target": "COIL_rung_main_0_5",
          "targetHandle": "input"
        },
        {
          "id": "e_COIL_rung_main_0_5_right-rail-rung_main_0_output_right-rail",
          "source": "COIL_rung_main_0_5",
          "sourceHandle": "output",
          "target": "right-rail-rung_main_0",
          "targetHandle": "right-rail"
        },
        {
          "id": "e_BLOCK_rung_main_0_3_VARIABLE_rung_main_0_6_ET_input",
          "source": "BLOCK_rung_main_0_3",
          "sourceHandle": "ET",
          "target": "VARIABLE_rung_main_0_6",
          "targetHandle": "input"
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
        639,
        134
      ],
      "nodes": [
        {
          "id": "left-rail-rung_main_1",
          "type": "powerRail",
          "position": {
            "x": 0,
            "y": 30
          },
          "draggable": false,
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
            "numericId": "1158"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "right-rail-rung_main_1",
          "type": "powerRail",
          "position": {
            "x": 636,
            "y": 30
          },
          "draggable": false,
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
            "numericId": "1159"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "CONTACT_rung_main_1_2",
          "type": "contact",
          "position": {
            "x": 110,
            "y": 38
          },
          "draggable": false,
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
            "numericId": "1173",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "BLOCK_rung_main_1_3",
          "type": "block",
          "position": {
            "x": 260,
            "y": 14
          },
          "draggable": false,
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
            "numericId": "1174",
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
              "name": "TOF",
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
              "name": "TOF0",
              "type": {
                "definition": "derived",
                "value": "TOF"
              }
            }
          },
          "width": 66,
          "height": 100,
          "measured": {
            "width": 66,
            "height": 100
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "VARIABLE_rung_main_1_4",
          "type": "variable",
          "position": {
            "x": 150,
            "y": 74
          },
          "draggable": false,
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
            "numericId": "1175",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "COIL_rung_main_1_5",
          "type": "coil",
          "position": {
            "x": 516,
            "y": 38
          },
          "draggable": false,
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
            "numericId": "1176",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "VARIABLE_rung_main_1_6",
          "type": "variable",
          "position": {
            "x": 356,
            "y": 74
          },
          "draggable": false,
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
            "numericId": "1177",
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
          },
          "selected": false,
          "dragging": false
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
        639,
        134
      ],
      "nodes": [
        {
          "id": "left-rail-rung_main_2",
          "type": "powerRail",
          "position": {
            "x": 0,
            "y": 30
          },
          "draggable": false,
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
            "numericId": "1160"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "right-rail-rung_main_2",
          "type": "powerRail",
          "position": {
            "x": 636,
            "y": 30
          },
          "draggable": false,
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
            "numericId": "1161"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "CONTACT_rung_main_2_2",
          "type": "contact",
          "position": {
            "x": 110,
            "y": 38
          },
          "draggable": false,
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
            "numericId": "1178",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "BLOCK_rung_main_2_3",
          "type": "block",
          "position": {
            "x": 260,
            "y": 14
          },
          "draggable": false,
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
            "numericId": "1179",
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
              "name": "TP",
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
              "name": "TP0",
              "type": {
                "definition": "derived",
                "value": "TP"
              }
            }
          },
          "width": 66,
          "height": 100,
          "measured": {
            "width": 66,
            "height": 100
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "VARIABLE_rung_main_2_4",
          "type": "variable",
          "position": {
            "x": 150,
            "y": 74
          },
          "draggable": false,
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
            "numericId": "1180",
            "variable": {
              "name": "T#2s"
            },
            "executionOrder": 0,
            "variant": "input",
            "block": {
              "id": "BLOCK_rung_main_2_3",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "COIL_rung_main_2_5",
          "type": "coil",
          "position": {
            "x": 516,
            "y": 38
          },
          "draggable": false,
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
            "numericId": "1181",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "VARIABLE_rung_main_2_6",
          "type": "variable",
          "position": {
            "x": 356,
            "y": 74
          },
          "draggable": false,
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
            "numericId": "1182",
            "variable": {
              "name": ""
            },
            "executionOrder": 0,
            "variant": "output",
            "block": {
              "id": "BLOCK_rung_main_2_3",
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
          },
          "selected": false,
          "dragging": false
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
          "id": "e_VARIABLE_rung_main_2_4_BLOCK_rung_main_2_3_output_PT",
          "source": "VARIABLE_rung_main_2_4",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_2_3",
          "targetHandle": "PT"
        },
        {
          "id": "e_CONTACT_rung_main_2_2_BLOCK_rung_main_2_3_output_IN",
          "source": "CONTACT_rung_main_2_2",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_2_3",
          "targetHandle": "IN"
        },
        {
          "id": "e_BLOCK_rung_main_2_3_COIL_rung_main_2_5_Q_input",
          "source": "BLOCK_rung_main_2_3",
          "sourceHandle": "Q",
          "target": "COIL_rung_main_2_5",
          "targetHandle": "input"
        },
        {
          "id": "e_COIL_rung_main_2_5_right-rail-rung_main_2_output_right-rail",
          "source": "COIL_rung_main_2_5",
          "sourceHandle": "output",
          "target": "right-rail-rung_main_2",
          "targetHandle": "right-rail"
        },
        {
          "id": "e_BLOCK_rung_main_2_3_VARIABLE_rung_main_2_6_ET_input",
          "source": "BLOCK_rung_main_2_3",
          "sourceHandle": "ET",
          "target": "VARIABLE_rung_main_2_6",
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
        639,
        134
      ],
      "nodes": [
        {
          "id": "left-rail-rung_main_3",
          "type": "powerRail",
          "position": {
            "x": 0,
            "y": 30
          },
          "draggable": false,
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
            "numericId": "1162"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "right-rail-rung_main_3",
          "type": "powerRail",
          "position": {
            "x": 636,
            "y": 30
          },
          "draggable": false,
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
            "numericId": "1163"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "CONTACT_rung_main_3_2",
          "type": "contact",
          "position": {
            "x": 110,
            "y": 38
          },
          "draggable": false,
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
            "numericId": "1183",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "BLOCK_rung_main_3_3",
          "type": "block",
          "position": {
            "x": 260,
            "y": 14
          },
          "draggable": false,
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
            "numericId": "1184",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "VARIABLE_rung_main_3_4",
          "type": "variable",
          "position": {
            "x": 150,
            "y": 74
          },
          "draggable": false,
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
            "numericId": "1185",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "COIL_rung_main_3_5",
          "type": "coil",
          "position": {
            "x": 516,
            "y": 38
          },
          "draggable": false,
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
            "numericId": "1186",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "VARIABLE_rung_main_3_6",
          "type": "variable",
          "position": {
            "x": 356,
            "y": 74
          },
          "draggable": false,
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
            "numericId": "1187",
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
          },
          "selected": false,
          "dragging": false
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
        639,
        134
      ],
      "nodes": [
        {
          "id": "left-rail-rung_main_4",
          "type": "powerRail",
          "position": {
            "x": 0,
            "y": 30
          },
          "draggable": false,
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
            "numericId": "1164"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "right-rail-rung_main_4",
          "type": "powerRail",
          "position": {
            "x": 636,
            "y": 30
          },
          "draggable": false,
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
            "numericId": "1165"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "CONTACT_rung_main_4_2",
          "type": "contact",
          "position": {
            "x": 110,
            "y": 38
          },
          "draggable": false,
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
            "numericId": "1188",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "BLOCK_rung_main_4_3",
          "type": "block",
          "position": {
            "x": 260,
            "y": 14
          },
          "draggable": false,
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
            "numericId": "1189",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "VARIABLE_rung_main_4_4",
          "type": "variable",
          "position": {
            "x": 150,
            "y": 74
          },
          "draggable": false,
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
            "numericId": "1190",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "COIL_rung_main_4_5",
          "type": "coil",
          "position": {
            "x": 516,
            "y": 38
          },
          "draggable": false,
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
            "numericId": "1191",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "VARIABLE_rung_main_4_6",
          "type": "variable",
          "position": {
            "x": 356,
            "y": 74
          },
          "draggable": false,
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
            "numericId": "1192",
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
          },
          "selected": false,
          "dragging": false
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
        343,
        120
      ],
      "nodes": [
        {
          "id": "left-rail-rung_main_5",
          "type": "powerRail",
          "position": {
            "x": 0,
            "y": 30
          },
          "draggable": false,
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
            "numericId": "1166"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "right-rail-rung_main_5",
          "type": "powerRail",
          "position": {
            "x": 340,
            "y": 30
          },
          "draggable": false,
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
            "numericId": "1167"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "CONTACT_rung_main_5_2",
          "type": "contact",
          "position": {
            "x": 110,
            "y": 38
          },
          "draggable": false,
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
            "numericId": "1193",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "COIL_rung_main_5_3",
          "type": "coil",
          "position": {
            "x": 220,
            "y": 38
          },
          "draggable": false,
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
            "numericId": "1194",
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
          },
          "selected": false,
          "dragging": false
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
    }
  ]
}
END_PROGRAM