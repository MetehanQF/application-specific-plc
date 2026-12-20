PROGRAM main
  VAR
    a : BOOL AT %IX0.0;
    b : BOOL AT %IX0.1;
    c : BOOL AT %IX0.2;
    d : BOOL AT %IX0.3;
    q0 : BOOL AT %QX0.0;
    q1 : BOOL AT %QX0.1;
    q2 : BOOL AT %QX0.2;
    q3 : BOOL AT %QX0.3;
    CTU0 : CTU;
    CTD0 : CTD;
    CTUD0 : CTUD;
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
        174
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
            "numericId": "1129"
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
            "numericId": "1130"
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
            "numericId": "1135",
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
            "numericId": "1136",
            "executionOrder": 0,
            "executionControl": false,
            "lockExecutionControl": false,
            "connectedVariables": [
              {
                "handleId": "R",
                "type": "input",
                "variable": {
                  "name": "d"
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
                  "name": ""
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
            "numericId": "1137",
            "variable": {
              "name": "d"
            },
            "executionOrder": 0,
            "variant": "input",
            "block": {
              "id": "BLOCK_rung_main_0_3",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "VARIABLE_rung_main_0_5",
          "type": "variable",
          "position": {
            "x": 150,
            "y": 114
          },
          "draggable": false,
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
            "numericId": "1138",
            "variable": {
              "name": "3"
            },
            "executionOrder": 0,
            "variant": "input",
            "block": {
              "id": "BLOCK_rung_main_0_3",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "COIL_rung_main_0_6",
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
            "numericId": "1139",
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
          "id": "VARIABLE_rung_main_0_7",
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
            "numericId": "1140",
            "variable": {
              "name": ""
            },
            "executionOrder": 0,
            "variant": "output",
            "block": {
              "id": "BLOCK_rung_main_0_3",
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
          "id": "e_VARIABLE_rung_main_0_4_BLOCK_rung_main_0_3_output_R",
          "source": "VARIABLE_rung_main_0_4",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_0_3",
          "targetHandle": "R"
        },
        {
          "id": "e_VARIABLE_rung_main_0_5_BLOCK_rung_main_0_3_output_PV",
          "source": "VARIABLE_rung_main_0_5",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_0_3",
          "targetHandle": "PV"
        },
        {
          "id": "e_CONTACT_rung_main_0_2_BLOCK_rung_main_0_3_output_CU",
          "source": "CONTACT_rung_main_0_2",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_0_3",
          "targetHandle": "CU"
        },
        {
          "id": "e_BLOCK_rung_main_0_3_COIL_rung_main_0_6_Q_input",
          "source": "BLOCK_rung_main_0_3",
          "sourceHandle": "Q",
          "target": "COIL_rung_main_0_6",
          "targetHandle": "input"
        },
        {
          "id": "e_COIL_rung_main_0_6_right-rail-rung_main_0_output_right-rail",
          "source": "COIL_rung_main_0_6",
          "sourceHandle": "output",
          "target": "right-rail-rung_main_0",
          "targetHandle": "right-rail"
        },
        {
          "id": "e_BLOCK_rung_main_0_3_VARIABLE_rung_main_0_7_CV_input",
          "source": "BLOCK_rung_main_0_3",
          "sourceHandle": "CV",
          "target": "VARIABLE_rung_main_0_7",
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
        174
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
            "numericId": "1131"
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
            "numericId": "1132"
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
            "numericId": "1141",
            "executionOrder": 0,
            "variable": {
              "name": "b",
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
                "id": "CD",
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
                "id": "LD",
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
                "id": "CD",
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
                "id": "LD",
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
              "id": "CD",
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
            "numericId": "1142",
            "executionOrder": 0,
            "executionControl": false,
            "lockExecutionControl": false,
            "connectedVariables": [
              {
                "handleId": "LD",
                "type": "input",
                "variable": {
                  "name": "d"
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
                  "name": ""
                }
              }
            ],
            "variant": {
              "name": "CTD",
              "type": "function-block",
              "variables": [
                {
                  "name": "CD",
                  "class": "input",
                  "type": {
                    "definition": "base-type",
                    "value": "BOOL"
                  }
                },
                {
                  "name": "LD",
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
              "name": "CTD0",
              "type": {
                "definition": "derived",
                "value": "CTD"
              }
            }
          },
          "width": 66,
          "height": 140,
          "measured": {
            "width": 66,
            "height": 140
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
            "numericId": "1143",
            "variable": {
              "name": "d"
            },
            "executionOrder": 0,
            "variant": "input",
            "block": {
              "id": "BLOCK_rung_main_1_3",
              "handleId": "LD",
              "variableType": {
                "name": "LD",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "VARIABLE_rung_main_1_5",
          "type": "variable",
          "position": {
            "x": 150,
            "y": 114
          },
          "draggable": false,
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
            "numericId": "1144",
            "variable": {
              "name": "3"
            },
            "executionOrder": 0,
            "variant": "input",
            "block": {
              "id": "BLOCK_rung_main_1_3",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "COIL_rung_main_1_6",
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
            "numericId": "1145",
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
          "id": "VARIABLE_rung_main_1_7",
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
            "numericId": "1146",
            "variable": {
              "name": ""
            },
            "executionOrder": 0,
            "variant": "output",
            "block": {
              "id": "BLOCK_rung_main_1_3",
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
          "id": "e_VARIABLE_rung_main_1_4_BLOCK_rung_main_1_3_output_LD",
          "source": "VARIABLE_rung_main_1_4",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_1_3",
          "targetHandle": "LD"
        },
        {
          "id": "e_VARIABLE_rung_main_1_5_BLOCK_rung_main_1_3_output_PV",
          "source": "VARIABLE_rung_main_1_5",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_1_3",
          "targetHandle": "PV"
        },
        {
          "id": "e_CONTACT_rung_main_1_2_BLOCK_rung_main_1_3_output_CD",
          "source": "CONTACT_rung_main_1_2",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_1_3",
          "targetHandle": "CD"
        },
        {
          "id": "e_BLOCK_rung_main_1_3_COIL_rung_main_1_6_Q_input",
          "source": "BLOCK_rung_main_1_3",
          "sourceHandle": "Q",
          "target": "COIL_rung_main_1_6",
          "targetHandle": "input"
        },
        {
          "id": "e_COIL_rung_main_1_6_right-rail-rung_main_1_output_right-rail",
          "source": "COIL_rung_main_1_6",
          "sourceHandle": "output",
          "target": "right-rail-rung_main_1",
          "targetHandle": "right-rail"
        },
        {
          "id": "e_BLOCK_rung_main_1_3_VARIABLE_rung_main_1_7_CV_input",
          "source": "BLOCK_rung_main_1_3",
          "sourceHandle": "CV",
          "target": "VARIABLE_rung_main_1_7",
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
        254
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
            "numericId": "1133"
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
            "numericId": "1134"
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
            "numericId": "1147",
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
                "id": "CD",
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
                "id": "R",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 260,
                  "y": 170
                },
                "relPosition": {
                  "x": 0,
                  "y": 156
                },
                "id": "LD",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 260,
                  "y": 210
                },
                "relPosition": {
                  "x": 0,
                  "y": 196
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
                "id": "QU",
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
                "id": "QD",
                "position": "right",
                "type": "source",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 326,
                  "y": 130
                },
                "relPosition": {
                  "x": 66,
                  "y": 116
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
                "id": "CD",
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
                "id": "R",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 260,
                  "y": 170
                },
                "relPosition": {
                  "x": 0,
                  "y": 156
                },
                "id": "LD",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 260,
                  "y": 210
                },
                "relPosition": {
                  "x": 0,
                  "y": 196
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
                "id": "QU",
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
                "id": "QD",
                "position": "right",
                "type": "source",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 326,
                  "y": 130
                },
                "relPosition": {
                  "x": 66,
                  "y": 116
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
              "id": "QU",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "numericId": "1148",
            "executionOrder": 0,
            "executionControl": false,
            "lockExecutionControl": false,
            "connectedVariables": [
              {
                "handleId": "CD",
                "type": "input",
                "variable": {
                  "name": "b"
                }
              },
              {
                "handleId": "R",
                "type": "input",
                "variable": {
                  "name": "d"
                }
              },
              {
                "handleId": "LD",
                "type": "input",
                "variable": {
                  "name": "c"
                }
              },
              {
                "handleId": "PV",
                "type": "input",
                "variable": {
                  "name": "2"
                }
              },
              {
                "handleId": "QD",
                "type": "output",
                "variable": {
                  "name": "q3"
                }
              },
              {
                "handleId": "CV",
                "type": "output",
                "variable": {
                  "name": ""
                }
              }
            ],
            "variant": {
              "name": "CTUD",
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
                  "name": "CD",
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
                  "name": "LD",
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
                  "name": "QU",
                  "class": "output",
                  "type": {
                    "definition": "base-type",
                    "value": "BOOL"
                  }
                },
                {
                  "name": "QD",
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
              "name": "CTUD0",
              "type": {
                "definition": "derived",
                "value": "CTUD"
              }
            }
          },
          "width": 66,
          "height": 220,
          "measured": {
            "width": 66,
            "height": 220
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
            "numericId": "1149",
            "variable": {
              "name": "b"
            },
            "executionOrder": 0,
            "variant": "input",
            "block": {
              "id": "BLOCK_rung_main_2_3",
              "handleId": "CD",
              "variableType": {
                "name": "CD",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "VARIABLE_rung_main_2_5",
          "type": "variable",
          "position": {
            "x": 150,
            "y": 114
          },
          "draggable": false,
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
            "numericId": "1150",
            "variable": {
              "name": "d"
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "VARIABLE_rung_main_2_6",
          "type": "variable",
          "position": {
            "x": 150,
            "y": 154
          },
          "draggable": false,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 230,
                  "y": 170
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
                  "y": 170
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
                "y": 170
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
            "numericId": "1151",
            "variable": {
              "name": "c"
            },
            "executionOrder": 0,
            "variant": "input",
            "block": {
              "id": "BLOCK_rung_main_2_3",
              "handleId": "LD",
              "variableType": {
                "name": "LD",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "VARIABLE_rung_main_2_7",
          "type": "variable",
          "position": {
            "x": 150,
            "y": 194
          },
          "draggable": false,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 230,
                  "y": 210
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
                  "y": 210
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
                "y": 210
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
            "numericId": "1152",
            "variable": {
              "name": "2"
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "COIL_rung_main_2_8",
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
            "numericId": "1153",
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
          "id": "VARIABLE_rung_main_2_9",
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
            "numericId": "1154",
            "variable": {
              "name": "q3"
            },
            "executionOrder": 0,
            "variant": "output",
            "block": {
              "id": "BLOCK_rung_main_2_3",
              "handleId": "QD",
              "variableType": {
                "name": "QD",
                "class": "output",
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
          },
          "selected": false,
          "dragging": false
        },
        {
          "id": "VARIABLE_rung_main_2_10",
          "type": "variable",
          "position": {
            "x": 356,
            "y": 114
          },
          "draggable": false,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 356,
                  "y": 130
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
                  "y": 130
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
                "y": 130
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
            "numericId": "1155",
            "variable": {
              "name": ""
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
          "id": "e_VARIABLE_rung_main_2_4_BLOCK_rung_main_2_3_output_CD",
          "source": "VARIABLE_rung_main_2_4",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_2_3",
          "targetHandle": "CD"
        },
        {
          "id": "e_VARIABLE_rung_main_2_5_BLOCK_rung_main_2_3_output_R",
          "source": "VARIABLE_rung_main_2_5",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_2_3",
          "targetHandle": "R"
        },
        {
          "id": "e_VARIABLE_rung_main_2_6_BLOCK_rung_main_2_3_output_LD",
          "source": "VARIABLE_rung_main_2_6",
          "sourceHandle": "output",
          "target": "BLOCK_rung_main_2_3",
          "targetHandle": "LD"
        },
        {
          "id": "e_VARIABLE_rung_main_2_7_BLOCK_rung_main_2_3_output_PV",
          "source": "VARIABLE_rung_main_2_7",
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
          "id": "e_BLOCK_rung_main_2_3_COIL_rung_main_2_8_QU_input",
          "source": "BLOCK_rung_main_2_3",
          "sourceHandle": "QU",
          "target": "COIL_rung_main_2_8",
          "targetHandle": "input"
        },
        {
          "id": "e_COIL_rung_main_2_8_right-rail-rung_main_2_output_right-rail",
          "source": "COIL_rung_main_2_8",
          "sourceHandle": "output",
          "target": "right-rail-rung_main_2",
          "targetHandle": "right-rail"
        },
        {
          "id": "e_BLOCK_rung_main_2_3_VARIABLE_rung_main_2_9_QD_input",
          "source": "BLOCK_rung_main_2_3",
          "sourceHandle": "QD",
          "target": "VARIABLE_rung_main_2_9",
          "targetHandle": "input"
        },
        {
          "id": "e_BLOCK_rung_main_2_3_VARIABLE_rung_main_2_10_CV_input",
          "source": "BLOCK_rung_main_2_3",
          "sourceHandle": "CV",
          "target": "VARIABLE_rung_main_2_10",
          "targetHandle": "input"
        }
      ],
      "selectedNodes": [],
      "handleBranches": []
    }
  ]
}
END_PROGRAM