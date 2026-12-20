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
            "numericId": "1026"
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
            "numericId": "1027"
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
            "variant": "default",
            "numericId": "1034",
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
            "variant": "set",
            "numericId": "1035",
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
            "numericId": "1028"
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
            "numericId": "1029"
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
            "numericId": "1036",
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
          }
        },
        {
          "id": "COIL_rung_main_1_3",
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
            "variant": "reset",
            "numericId": "1037",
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
          "id": "e_CONTACT_rung_main_1_2_COIL_rung_main_1_3_output_input",
          "source": "CONTACT_rung_main_1_2",
          "sourceHandle": "output",
          "target": "COIL_rung_main_1_3",
          "targetHandle": "input"
        },
        {
          "id": "e_COIL_rung_main_1_3_right-rail-rung_main_1_output_right-rail",
          "source": "COIL_rung_main_1_3",
          "sourceHandle": "output",
          "target": "right-rail-rung_main_1",
          "targetHandle": "right-rail"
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
            "numericId": "1030"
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
            "x": 530,
            "y": 30
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 533,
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
                  "x": 533,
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
                "x": 533,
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
            "numericId": "1031"
          },
          "width": 3,
          "height": 40,
          "measured": {
            "width": 3,
            "height": 40
          }
        },
        {
          "id": "PARALLEL_open_rung_main_2_2",
          "type": "parallel",
          "position": {
            "x": 40,
            "y": 49
          },
          "draggable": false,
          "selectable": false,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 40,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 1
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 44,
                  "y": 50
                },
                "relPosition": {
                  "x": 4,
                  "y": 1
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 42,
                  "y": 51
                },
                "relPosition": {
                  "x": 2,
                  "y": 2
                },
                "id": "output-down",
                "position": "bottom",
                "type": "source",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 42,
                  "y": 49
                },
                "relPosition": {
                  "x": 2,
                  "y": 0
                },
                "id": "input-top",
                "position": "top",
                "type": "target",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 40,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 1
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 42,
                  "y": 49
                },
                "relPosition": {
                  "x": 2,
                  "y": 0
                },
                "id": "input-top",
                "position": "top",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 44,
                  "y": 50
                },
                "relPosition": {
                  "x": 4,
                  "y": 1
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 42,
                  "y": 51
                },
                "relPosition": {
                  "x": 2,
                  "y": 2
                },
                "id": "output-down",
                "position": "bottom",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 40,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 1
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 44,
                "y": 50
              },
              "relPosition": {
                "x": 4,
                "y": 1
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "parallelInputConnector": {
              "glbPosition": {
                "x": 42,
                "y": 49
              },
              "relPosition": {
                "x": 2,
                "y": 0
              },
              "id": "input-top",
              "position": "top",
              "type": "target",
              "isConnectable": false
            },
            "parallelOutputConnector": {
              "glbPosition": {
                "x": 42,
                "y": 51
              },
              "relPosition": {
                "x": 2,
                "y": 2
              },
              "id": "output-down",
              "position": "bottom",
              "type": "source",
              "isConnectable": false
            },
            "type": "open",
            "variable": {
              "name": ""
            },
            "numericId": "1038",
            "executionOrder": 0
          },
          "width": 4,
          "height": 2,
          "measured": {
            "width": 4,
            "height": 2
          }
        },
        {
          "id": "CONTACT_rung_main_2_3",
          "type": "contact",
          "position": {
            "x": 150,
            "y": 38
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 150,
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
                  "x": 174,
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
                  "x": 150,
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
                  "x": 174,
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
                "x": 150,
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
                "x": 174,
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
            "numericId": "1039",
            "executionOrder": 0,
            "variable": {
              "name": "c",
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
          "id": "CONTACT_rung_main_2_4",
          "type": "contact",
          "position": {
            "x": 150,
            "y": 128
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 150,
                  "y": 140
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
                  "x": 174,
                  "y": 140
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
                  "x": 150,
                  "y": 140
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
                  "x": 174,
                  "y": 140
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
                "x": 150,
                "y": 140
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
                "x": 174,
                "y": 140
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
              "name": "q1",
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
          "id": "PARALLEL_close_rung_main_2_5",
          "type": "parallel",
          "position": {
            "x": 190,
            "y": 49
          },
          "draggable": false,
          "selectable": false,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 190,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 1
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 194,
                  "y": 50
                },
                "relPosition": {
                  "x": 4,
                  "y": 1
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 192,
                  "y": 51
                },
                "relPosition": {
                  "x": 2,
                  "y": 2
                },
                "id": "input-down",
                "position": "bottom",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 192,
                  "y": 49
                },
                "relPosition": {
                  "x": 2,
                  "y": 0
                },
                "id": "output-top",
                "position": "top",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputHandles": [
              {
                "glbPosition": {
                  "x": 190,
                  "y": 50
                },
                "relPosition": {
                  "x": 0,
                  "y": 1
                },
                "id": "input",
                "position": "left",
                "type": "target",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 192,
                  "y": 51
                },
                "relPosition": {
                  "x": 2,
                  "y": 2
                },
                "id": "input-down",
                "position": "bottom",
                "type": "target",
                "isConnectable": false
              }
            ],
            "outputHandles": [
              {
                "glbPosition": {
                  "x": 194,
                  "y": 50
                },
                "relPosition": {
                  "x": 4,
                  "y": 1
                },
                "id": "output",
                "position": "right",
                "type": "source",
                "isConnectable": false
              },
              {
                "glbPosition": {
                  "x": 192,
                  "y": 49
                },
                "relPosition": {
                  "x": 2,
                  "y": 0
                },
                "id": "output-top",
                "position": "top",
                "type": "source",
                "isConnectable": false
              }
            ],
            "inputConnector": {
              "glbPosition": {
                "x": 190,
                "y": 50
              },
              "relPosition": {
                "x": 0,
                "y": 1
              },
              "id": "input",
              "position": "left",
              "type": "target",
              "isConnectable": false
            },
            "outputConnector": {
              "glbPosition": {
                "x": 194,
                "y": 50
              },
              "relPosition": {
                "x": 4,
                "y": 1
              },
              "id": "output",
              "position": "right",
              "type": "source",
              "isConnectable": false
            },
            "parallelInputConnector": {
              "glbPosition": {
                "x": 192,
                "y": 51
              },
              "relPosition": {
                "x": 2,
                "y": 2
              },
              "id": "input-down",
              "position": "bottom",
              "type": "target",
              "isConnectable": false
            },
            "parallelOutputConnector": {
              "glbPosition": {
                "x": 192,
                "y": 49
              },
              "relPosition": {
                "x": 2,
                "y": 0
              },
              "id": "output-top",
              "position": "top",
              "type": "source",
              "isConnectable": false
            },
            "type": "close",
            "variable": {
              "name": ""
            },
            "numericId": "1041",
            "executionOrder": 0
          },
          "width": 4,
          "height": 2,
          "measured": {
            "width": 4,
            "height": 2
          }
        },
        {
          "id": "CONTACT_rung_main_2_6",
          "type": "contact",
          "position": {
            "x": 300,
            "y": 38
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 300,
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
                  "x": 324,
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
                  "x": 300,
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
                  "x": 324,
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
                "x": 300,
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
                "x": 324,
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
            "numericId": "1042",
            "executionOrder": 0,
            "variable": {
              "name": "d",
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
          "id": "COIL_rung_main_2_7",
          "type": "coil",
          "position": {
            "x": 410,
            "y": 38
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 410,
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
                  "x": 438,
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
                  "x": 410,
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
                  "x": 438,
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
                "x": 410,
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
                "x": 438,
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
            "numericId": "1043",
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
          "id": "e_left-rail-rung_main_2_PARALLEL_open_rung_main_2_2_left-rail_input",
          "source": "left-rail-rung_main_2",
          "sourceHandle": "left-rail",
          "target": "PARALLEL_open_rung_main_2_2",
          "targetHandle": "input"
        },
        {
          "id": "e_PARALLEL_open_rung_main_2_2_CONTACT_rung_main_2_3_output_input",
          "source": "PARALLEL_open_rung_main_2_2",
          "sourceHandle": "output",
          "target": "CONTACT_rung_main_2_3",
          "targetHandle": "input"
        },
        {
          "id": "e_PARALLEL_open_rung_main_2_2_CONTACT_rung_main_2_4_output-down_input",
          "source": "PARALLEL_open_rung_main_2_2",
          "sourceHandle": "output-down",
          "target": "CONTACT_rung_main_2_4",
          "targetHandle": "input"
        },
        {
          "id": "e_CONTACT_rung_main_2_3_PARALLEL_close_rung_main_2_5_output_input",
          "source": "CONTACT_rung_main_2_3",
          "sourceHandle": "output",
          "target": "PARALLEL_close_rung_main_2_5",
          "targetHandle": "input"
        },
        {
          "id": "e_CONTACT_rung_main_2_4_PARALLEL_close_rung_main_2_5_output_input-down",
          "source": "CONTACT_rung_main_2_4",
          "sourceHandle": "output",
          "target": "PARALLEL_close_rung_main_2_5",
          "targetHandle": "input-down"
        },
        {
          "id": "e_PARALLEL_close_rung_main_2_5_CONTACT_rung_main_2_6_output_input",
          "source": "PARALLEL_close_rung_main_2_5",
          "sourceHandle": "output",
          "target": "CONTACT_rung_main_2_6",
          "targetHandle": "input"
        },
        {
          "id": "e_CONTACT_rung_main_2_6_COIL_rung_main_2_7_output_input",
          "source": "CONTACT_rung_main_2_6",
          "sourceHandle": "output",
          "target": "COIL_rung_main_2_7",
          "targetHandle": "input"
        },
        {
          "id": "e_COIL_rung_main_2_7_right-rail-rung_main_2_output_right-rail",
          "source": "COIL_rung_main_2_7",
          "sourceHandle": "output",
          "target": "right-rail-rung_main_2",
          "targetHandle": "right-rail"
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
            "numericId": "1032"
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
            "x": 450,
            "y": 30
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 453,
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
                  "x": 453,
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
                "x": 453,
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
            "numericId": "1033"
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
            "variant": "default",
            "numericId": "1044",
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
          "id": "CONTACT_rung_main_3_3",
          "type": "contact",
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
                  "x": 244,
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
                  "x": 244,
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
                "x": 244,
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
            "numericId": "1045",
            "executionOrder": 0,
            "variable": {
              "name": "c",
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
          "id": "COIL_rung_main_3_4",
          "type": "coil",
          "position": {
            "x": 330,
            "y": 38
          },
          "draggable": true,
          "selectable": true,
          "data": {
            "handles": [
              {
                "glbPosition": {
                  "x": 330,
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
                  "x": 358,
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
                  "x": 330,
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
                  "x": 358,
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
                "x": 330,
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
                "x": 358,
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
            "numericId": "1046",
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
          "id": "e_CONTACT_rung_main_3_2_CONTACT_rung_main_3_3_output_input",
          "source": "CONTACT_rung_main_3_2",
          "sourceHandle": "output",
          "target": "CONTACT_rung_main_3_3",
          "targetHandle": "input"
        },
        {
          "id": "e_CONTACT_rung_main_3_3_COIL_rung_main_3_4_output_input",
          "source": "CONTACT_rung_main_3_3",
          "sourceHandle": "output",
          "target": "COIL_rung_main_3_4",
          "targetHandle": "input"
        },
        {
          "id": "e_COIL_rung_main_3_4_right-rail-rung_main_3_output_right-rail",
          "source": "COIL_rung_main_3_4",
          "sourceHandle": "output",
          "target": "right-rail-rung_main_3",
          "targetHandle": "right-rail"
        }
      ],
      "selectedNodes": [],
      "handleBranches": []
    }
  ]
}
END_PROGRAM