/*
 * Academic License - for use in teaching, academic research, and meeting
 * course requirements at degree granting institutions only.  Not for
 * government, commercial, or other organizational use.
 *
 * File: IBR_v1.h
 *
 * Code generated for Simulink model 'IBR_v1'.
 *
 * Model version                  : 2.629
 * Simulink Coder version         : 9.8 (R2022b) 13-May-2022
 * C/C++ source code generated on : Sun Feb  9 23:48:07 2025
 *
 * Target selection: ert_shrlib.tlc
 * Embedded hardware selection: Intel->x86-64 (Windows64)
 * Code generation objectives: Unspecified
 * Validation result: Not run
 */

#ifndef RTW_HEADER_IBR_v1_h_
#define RTW_HEADER_IBR_v1_h_
#ifndef IBR_v1_COMMON_INCLUDES_
#define IBR_v1_COMMON_INCLUDES_
#include "rtwtypes.h"
#endif                                 /* IBR_v1_COMMON_INCLUDES_ */

#include "IBR_v1_types.h"
#include "Unified_Inverter.h"

/* Macros for accessing real-time model data structure */
#ifndef rtmGetErrorStatus
#define rtmGetErrorStatus(rtm)         ((rtm)->errorStatus)
#endif

#ifndef rtmSetErrorStatus
#define rtmSetErrorStatus(rtm, val)    ((rtm)->errorStatus = (val))
#endif

#ifndef rtmGetErrorStatusPointer
#define rtmGetErrorStatusPointer(rtm)  ((const char_T **)(&((rtm)->errorStatus)))
#endif

/* Block signals (default storage) */
typedef struct {
  real32_T debug[20];                  /* '<S2>/GFM_Controller_Master' */
  real32_T debug_d[20];                /* '<S1>/GFM_Controller_Master' */
  real32_T CastToSingle2[15];          /* '<S2>/Cast To Single2' */
  real32_T CastToSingle[14];           /* '<S2>/Cast To Single' */
  real_T UnitDelay1;                   /* '<S59>/Unit Delay1' */
  real_T UnitDelay1_l;                 /* '<S140>/Unit Delay1' */
  real_T StateSpace_o1[44];            /* '<S178>/State-Space' */
  real_T StateSpace_o2[18];            /* '<S178>/State-Space' */
  real_T Switch3;                      /* '<S133>/Switch3' */
  real_T Switch3_a;                    /* '<S135>/Switch3' */
  real_T Switch3_m;                    /* '<S137>/Switch3' */
  real_T Switch3_b;                    /* '<S52>/Switch3' */
  real_T Switch3_j;                    /* '<S54>/Switch3' */
  real_T Switch3_h;                    /* '<S56>/Switch3' */
  real_T V[6];                         /* '<S140>/MATLAB Function' */
  real_T V_m[6];                       /* '<S59>/MATLAB Function' */
  real_T UnitDelay_i[5];               /* '<S93>/Unit Delay' */
  real_T GFM_Controller_Master_o1_e[5];/* '<S1>/GFM_Controller_Master' */
  real_T UnitDelay5;                   /* '<S64>/Unit Delay5' */
  real_T UnitDelay5_l;                 /* '<S145>/Unit Delay5' */
  real_T Switch1;                      /* '<S15>/Switch1' */
  real_T Saturation;                   /* '<S166>/Saturation' */
  real_T Saturation_g;                 /* '<S168>/Saturation' */
  real_T Saturation_e;                 /* '<S170>/Saturation' */
  real_T Saturation_l;                 /* '<S160>/Saturation' */
  real_T Saturation_e3;                /* '<S162>/Saturation' */
  real_T Saturation_i;                 /* '<S87>/Saturation' */
  real_T Saturation_ep;                /* '<S79>/Saturation' */
  real_T Saturation_iy;                /* '<S81>/Saturation' */
  real_T rtb_Gain_e_m;
  real_T rtb_Product2_idx_0;
  real_T rtb_Product2_idx_1;
  real_T rtb_Product2_idx_2;
  real_T rtb_Product2_k_idx_0;
  real_T rtb_Product2_k_idx_1;
  real_T rtb_Product2_k_idx_2;
  real_T rtb_Gain_e_c;
  real_T rtb_Gain_e_k;
  real32_T Switch;                     /* '<S5>/Switch' */
  int32_T i;
  boolean_T XOR1;                      /* '<S5>/XOR1' */
} B_IBR_v1_T;

/* Block states (default storage) for system '<Root>' */
typedef struct {
  real_T UnitDelay_DSTATE[5];          /* '<S12>/Unit Delay' */
  real_T UnitDelay5_DSTATE;            /* '<S64>/Unit Delay5' */
  real_T UnitDelay6_DSTATE;            /* '<S64>/Unit Delay6' */
  real_T UnitDelay_DSTATE_e[5];        /* '<S93>/Unit Delay' */
  real_T UnitDelay5_DSTATE_l;          /* '<S145>/Unit Delay5' */
  real_T UnitDelay6_DSTATE_f;          /* '<S145>/Unit Delay6' */
  real_T UnitDelay1_DSTATE;            /* '<S59>/Unit Delay1' */
  real_T UnitDelay1_DSTATE_g;          /* '<S140>/Unit Delay1' */
  real_T StateSpace_DSTATE[19];        /* '<S178>/State-Space' */
  real_T UnitDelay1_DSTATE_k[14];      /* '<Root>/Unit Delay1' */
  real_T UnitDelay_DSTATE_p[14];       /* '<Root>/Unit Delay' */
  struct {
    void *AS;
    void *BS;
    void *CS;
    void *DS;
    void *DX_COL;
    void *BD_COL;
    void *TMP1;
    void *TMP2;
    void *XTMP;
    void *SWITCH_STATUS;
    void *SWITCH_STATUS_INIT;
    void *SW_CHG;
    void *G_STATE;
    void *USWLAST;
    void *XKM12;
    void *XKP12;
    void *XLAST;
    void *ULAST;
    void *IDX_SW_CHG;
    void *Y_SWITCH;
    void *SWITCH_TYPES;
    void *IDX_OUT_SW;
    void *SWITCH_TOPO_SAVED_IDX;
    void *SWITCH_MAP;
  } StateSpace_PWORK;                  /* '<S178>/State-Space' */

  real32_T DiscreteTimeIntegrator_DSTATE;/* '<S8>/Discrete-Time Integrator' */
  real32_T DiscreteTimeIntegrator_DSTATE_c;/* '<S6>/Discrete-Time Integrator' */
  int_T StateSpace_IWORK[11];          /* '<S178>/State-Space' */
  int8_T DiscreteTimeIntegrator_PrevRese;/* '<S8>/Discrete-Time Integrator' */
  int8_T DiscreteTimeIntegrator_PrevRe_f;/* '<S6>/Discrete-Time Integrator' */
  MdlrefDW_Unified_Inverter_T GFM_Controller_Master_InstanceD;/* '<S2>/GFM_Controller_Master' */
  MdlrefDW_Unified_Inverter_T GFM_Controller_Master_Instanc_n;/* '<S1>/GFM_Controller_Master' */
} DW_IBR_v1_T;

/* Invariant block signals (default storage) */
typedef struct {
  const real_T DataTypeConversion2;    /* '<S140>/Data Type Conversion2' */
  const real_T DataTypeConversion2_o;  /* '<S59>/Data Type Conversion2' */
  const boolean_T Compare;             /* '<S141>/Compare' */
  const boolean_T Compare_m;           /* '<S60>/Compare' */
} ConstB_IBR_v1_T;

/* External inputs (root inport signals with default storage) */
typedef struct {
  real32_T gfm_cmd[7];                 /* '<Root>/gfm_cmd' */
  real32_T gfm_param[15];              /* '<Root>/gfm_param' */
  real32_T gfl_cmd[7];                 /* '<Root>/gfl_cmd' */
  real32_T gfl_param[15];              /* '<Root>/gfl_param' */
} ExtU_IBR_v1_T;

/* External outputs (root outports fed by signals with default storage) */
typedef struct {
  real_T gfm_debug[20];                /* '<Root>/gfm_debug' */
  real_T gfl_debug[20];                /* '<Root>/gfl_debug' */
} ExtY_IBR_v1_T;

/* Real-time Model Data Structure */
struct tag_RTM_IBR_v1_T {
  const char_T *errorStatus;
};

/* Block signals (default storage) */
extern B_IBR_v1_T IBR_v1_B;

/* Block states (default storage) */
extern DW_IBR_v1_T IBR_v1_DW;

/* External inputs (root inport signals with default storage) */
extern ExtU_IBR_v1_T IBR_v1_U;

/* External outputs (root outports fed by signals with default storage) */
extern ExtY_IBR_v1_T IBR_v1_Y;
extern const ConstB_IBR_v1_T IBR_v1_ConstB;/* constant block i/o */

/* Model entry point functions */
extern void IBR_v1_initialize(void);
extern void IBR_v1_step(void);
extern void IBR_v1_terminate(void);

/* Real-time Model object */
extern RT_MODEL_IBR_v1_T *const IBR_v1_M;

/*-
 * These blocks were eliminated from the model due to optimizations:
 *
 * Block '<S5>/Constant11' : Unused code path elimination
 * Block '<S5>/Constant12' : Unused code path elimination
 * Block '<S5>/Constant14' : Unused code path elimination
 * Block '<S5>/Scope' : Unused code path elimination
 * Block '<S5>/Scope2' : Unused code path elimination
 * Block '<S7>/Constant11' : Unused code path elimination
 * Block '<S7>/Constant12' : Unused code path elimination
 * Block '<S7>/Constant14' : Unused code path elimination
 * Block '<S7>/Scope' : Unused code path elimination
 * Block '<S7>/Scope2' : Unused code path elimination
 * Block '<S12>/Constant1' : Unused code path elimination
 * Block '<S12>/NOT' : Unused code path elimination
 * Block '<S12>/Scope' : Unused code path elimination
 * Block '<S12>/Scope1' : Unused code path elimination
 * Block '<S79>/Sum' : Unused code path elimination
 * Block '<S81>/Sum' : Unused code path elimination
 * Block '<S83>/Sum' : Unused code path elimination
 * Block '<S85>/Sum' : Unused code path elimination
 * Block '<S87>/Sum' : Unused code path elimination
 * Block '<S89>/Sum' : Unused code path elimination
 * Block '<S93>/Constant1' : Unused code path elimination
 * Block '<S93>/NOT' : Unused code path elimination
 * Block '<S93>/Scope' : Unused code path elimination
 * Block '<S93>/Scope1' : Unused code path elimination
 * Block '<S160>/Sum' : Unused code path elimination
 * Block '<S162>/Sum' : Unused code path elimination
 * Block '<S164>/Sum' : Unused code path elimination
 * Block '<S166>/Sum' : Unused code path elimination
 * Block '<S168>/Sum' : Unused code path elimination
 * Block '<S170>/Sum' : Unused code path elimination
 * Block '<S5>/Cast To Single' : Eliminate redundant data type conversion
 * Block '<S5>/Cast To Single5' : Eliminate redundant data type conversion
 * Block '<S1>/Cast To Double1' : Eliminate redundant data type conversion
 * Block '<S7>/Cast To Single' : Eliminate redundant data type conversion
 * Block '<S7>/Cast To Single5' : Eliminate redundant data type conversion
 * Block '<S2>/Cast To Double1' : Eliminate redundant data type conversion
 * Block '<S13>/Kv' : Eliminated nontunable gain of 1
 * Block '<S13>/Kv1' : Eliminated nontunable gain of 1
 * Block '<S21>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S22>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S23>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S24>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S25>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S26>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S14>/Kv' : Eliminated nontunable gain of 1
 * Block '<S14>/Kv1' : Eliminated nontunable gain of 1
 * Block '<S36>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S37>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S38>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S39>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S40>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S41>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S52>/Data Type  Conversion' : Eliminate redundant data type conversion
 * Block '<S54>/Data Type  Conversion' : Eliminate redundant data type conversion
 * Block '<S56>/Data Type  Conversion' : Eliminate redundant data type conversion
 * Block '<S72>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S94>/Kv' : Eliminated nontunable gain of 1
 * Block '<S94>/Kv1' : Eliminated nontunable gain of 1
 * Block '<S102>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S103>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S104>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S105>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S106>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S107>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S95>/Kv' : Eliminated nontunable gain of 1
 * Block '<S95>/Kv1' : Eliminated nontunable gain of 1
 * Block '<S117>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S118>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S119>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S120>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S121>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S122>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S133>/Data Type  Conversion' : Eliminate redundant data type conversion
 * Block '<S135>/Data Type  Conversion' : Eliminate redundant data type conversion
 * Block '<S137>/Data Type  Conversion' : Eliminate redundant data type conversion
 * Block '<S153>/do not delete this gain' : Eliminated nontunable gain of 1
 * Block '<S5>/Constant8' : Unused code path elimination
 * Block '<S7>/Constant8' : Unused code path elimination
 * Block '<S52>/C4' : Unused code path elimination
 * Block '<S53>/Digital Clock' : Unused code path elimination
 * Block '<S53>/Look-Up Table' : Unused code path elimination
 * Block '<S54>/C4' : Unused code path elimination
 * Block '<S55>/Digital Clock' : Unused code path elimination
 * Block '<S55>/Look-Up Table' : Unused code path elimination
 * Block '<S56>/C4' : Unused code path elimination
 * Block '<S57>/Digital Clock' : Unused code path elimination
 * Block '<S57>/Look-Up Table' : Unused code path elimination
 * Block '<S15>/C4' : Unused code path elimination
 * Block '<S15>/Constant1' : Unused code path elimination
 * Block '<S15>/Constant2' : Unused code path elimination
 * Block '<S15>/Constant3' : Unused code path elimination
 * Block '<S15>/Constant5' : Unused code path elimination
 * Block '<S58>/Digital Clock' : Unused code path elimination
 * Block '<S58>/Look-Up Table' : Unused code path elimination
 * Block '<S133>/C4' : Unused code path elimination
 * Block '<S134>/Digital Clock' : Unused code path elimination
 * Block '<S134>/Look-Up Table' : Unused code path elimination
 * Block '<S135>/C4' : Unused code path elimination
 * Block '<S136>/Digital Clock' : Unused code path elimination
 * Block '<S136>/Look-Up Table' : Unused code path elimination
 * Block '<S137>/C4' : Unused code path elimination
 * Block '<S138>/Digital Clock' : Unused code path elimination
 * Block '<S138>/Look-Up Table' : Unused code path elimination
 * Block '<S96>/C4' : Unused code path elimination
 * Block '<S96>/Constant1' : Unused code path elimination
 * Block '<S96>/Constant2' : Unused code path elimination
 * Block '<S96>/Constant3' : Unused code path elimination
 * Block '<S96>/Constant5' : Unused code path elimination
 * Block '<S139>/Digital Clock' : Unused code path elimination
 * Block '<S139>/Look-Up Table' : Unused code path elimination
 */

/*-
 * The generated code includes comments that allow you to trace directly
 * back to the appropriate location in the model.  The basic format
 * is <system>/block_name, where system is the system number (uniquely
 * assigned by Simulink) and block_name is the name of the block.
 *
 * Use the MATLAB hilite_system command to trace the generated code back
 * to the model.  For example,
 *
 * hilite_system('<S3>')    - opens system 3
 * hilite_system('<S3>/Kp') - opens and selects block Kp which resides in S3
 *
 * Here is the system hierarchy for this model
 *
 * '<Root>' : 'IBR_v1'
 * '<S1>'   : 'IBR_v1/GFL1'
 * '<S2>'   : 'IBR_v1/GFM1'
 * '<S3>'   : 'IBR_v1/Plant'
 * '<S4>'   : 'IBR_v1/powergui'
 * '<S5>'   : 'IBR_v1/GFL1/CMD_GFM1'
 * '<S6>'   : 'IBR_v1/GFL1/CMD_GFM1/resetable clock'
 * '<S7>'   : 'IBR_v1/GFM1/CMD_GFM1'
 * '<S8>'   : 'IBR_v1/GFM1/CMD_GFM1/resetable clock'
 * '<S9>'   : 'IBR_v1/Plant/Plant'
 * '<S10>'  : 'IBR_v1/Plant/Plant1'
 * '<S11>'  : 'IBR_v1/Plant/Three-Phase Transformer (Two Windings)3'
 * '<S12>'  : 'IBR_v1/Plant/Plant/Plant Simulation'
 * '<S13>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement1'
 * '<S14>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement2'
 * '<S15>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase Breaker3'
 * '<S16>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter'
 * '<S17>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Vdc1'
 * '<S18>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement1/Mode I'
 * '<S19>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement1/Mode V'
 * '<S20>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement1/Model'
 * '<S21>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement1/Model/I A:'
 * '<S22>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement1/Model/I B:'
 * '<S23>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement1/Model/I C:'
 * '<S24>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement1/Model/U A:'
 * '<S25>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement1/Model/U B:'
 * '<S26>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement1/Model/U C:'
 * '<S27>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement1/Model/I A:/Model'
 * '<S28>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement1/Model/I B:/Model'
 * '<S29>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement1/Model/I C:/Model'
 * '<S30>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement1/Model/U A:/Model'
 * '<S31>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement1/Model/U B:/Model'
 * '<S32>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement1/Model/U C:/Model'
 * '<S33>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement2/Mode I'
 * '<S34>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement2/Mode V'
 * '<S35>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement2/Model'
 * '<S36>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement2/Model/I A:'
 * '<S37>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement2/Model/I B:'
 * '<S38>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement2/Model/I C:'
 * '<S39>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement2/Model/U A:'
 * '<S40>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement2/Model/U B:'
 * '<S41>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement2/Model/U C:'
 * '<S42>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement2/Model/I A:/Model'
 * '<S43>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement2/Model/I B:/Model'
 * '<S44>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement2/Model/I C:/Model'
 * '<S45>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement2/Model/U A:/Model'
 * '<S46>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement2/Model/U B:/Model'
 * '<S47>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase V-I Measurement2/Model/U C:/Model'
 * '<S48>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase Breaker3/Breaker A'
 * '<S49>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase Breaker3/Breaker B'
 * '<S50>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase Breaker3/Breaker C'
 * '<S51>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase Breaker3/Stair Generator'
 * '<S52>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase Breaker3/Breaker A/Model'
 * '<S53>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase Breaker3/Breaker A/Model/Timer'
 * '<S54>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase Breaker3/Breaker B/Model'
 * '<S55>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase Breaker3/Breaker B/Model/Timer'
 * '<S56>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase Breaker3/Breaker C/Model'
 * '<S57>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase Breaker3/Breaker C/Model/Timer'
 * '<S58>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Three-Phase Breaker3/Stair Generator/Model'
 * '<S59>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model'
 * '<S60>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Compare To Constant1'
 * '<S61>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/MATLAB Function'
 * '<S62>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/MATLAB Function1'
 * '<S63>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power'
 * '<S64>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Prediction_Vdc'
 * '<S65>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Dm1'
 * '<S66>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Dm2'
 * '<S67>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Dm3'
 * '<S68>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Dp1'
 * '<S69>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Dp2'
 * '<S70>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Dp3'
 * '<S71>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Ip'
 * '<S72>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Vdc1'
 * '<S73>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Vm1'
 * '<S74>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Vm2'
 * '<S75>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Vm3'
 * '<S76>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Vp1'
 * '<S77>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Vp2'
 * '<S78>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Vp3'
 * '<S79>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Dm1/Model'
 * '<S80>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Dm1/Model/Measurement list'
 * '<S81>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Dm2/Model'
 * '<S82>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Dm2/Model/Measurement list'
 * '<S83>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Dm3/Model'
 * '<S84>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Dm3/Model/Measurement list'
 * '<S85>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Dp1/Model'
 * '<S86>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Dp1/Model/Measurement list'
 * '<S87>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Dp2/Model'
 * '<S88>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Dp2/Model/Measurement list'
 * '<S89>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Dp3/Model'
 * '<S90>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Dp3/Model/Measurement list'
 * '<S91>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Two-Level Converter/Model/Power/Vdc1/Model'
 * '<S92>'  : 'IBR_v1/Plant/Plant/Plant Simulation/Vdc1/Model'
 * '<S93>'  : 'IBR_v1/Plant/Plant1/Plant Simulation'
 * '<S94>'  : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement1'
 * '<S95>'  : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement2'
 * '<S96>'  : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase Breaker3'
 * '<S97>'  : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter'
 * '<S98>'  : 'IBR_v1/Plant/Plant1/Plant Simulation/Vdc1'
 * '<S99>'  : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement1/Mode I'
 * '<S100>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement1/Mode V'
 * '<S101>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement1/Model'
 * '<S102>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement1/Model/I A:'
 * '<S103>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement1/Model/I B:'
 * '<S104>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement1/Model/I C:'
 * '<S105>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement1/Model/U A:'
 * '<S106>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement1/Model/U B:'
 * '<S107>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement1/Model/U C:'
 * '<S108>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement1/Model/I A:/Model'
 * '<S109>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement1/Model/I B:/Model'
 * '<S110>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement1/Model/I C:/Model'
 * '<S111>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement1/Model/U A:/Model'
 * '<S112>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement1/Model/U B:/Model'
 * '<S113>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement1/Model/U C:/Model'
 * '<S114>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement2/Mode I'
 * '<S115>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement2/Mode V'
 * '<S116>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement2/Model'
 * '<S117>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement2/Model/I A:'
 * '<S118>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement2/Model/I B:'
 * '<S119>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement2/Model/I C:'
 * '<S120>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement2/Model/U A:'
 * '<S121>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement2/Model/U B:'
 * '<S122>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement2/Model/U C:'
 * '<S123>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement2/Model/I A:/Model'
 * '<S124>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement2/Model/I B:/Model'
 * '<S125>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement2/Model/I C:/Model'
 * '<S126>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement2/Model/U A:/Model'
 * '<S127>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement2/Model/U B:/Model'
 * '<S128>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase V-I Measurement2/Model/U C:/Model'
 * '<S129>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase Breaker3/Breaker A'
 * '<S130>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase Breaker3/Breaker B'
 * '<S131>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase Breaker3/Breaker C'
 * '<S132>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase Breaker3/Stair Generator'
 * '<S133>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase Breaker3/Breaker A/Model'
 * '<S134>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase Breaker3/Breaker A/Model/Timer'
 * '<S135>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase Breaker3/Breaker B/Model'
 * '<S136>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase Breaker3/Breaker B/Model/Timer'
 * '<S137>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase Breaker3/Breaker C/Model'
 * '<S138>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase Breaker3/Breaker C/Model/Timer'
 * '<S139>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Three-Phase Breaker3/Stair Generator/Model'
 * '<S140>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model'
 * '<S141>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Compare To Constant1'
 * '<S142>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/MATLAB Function'
 * '<S143>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/MATLAB Function1'
 * '<S144>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power'
 * '<S145>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Prediction_Vdc'
 * '<S146>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Dm1'
 * '<S147>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Dm2'
 * '<S148>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Dm3'
 * '<S149>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Dp1'
 * '<S150>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Dp2'
 * '<S151>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Dp3'
 * '<S152>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Ip'
 * '<S153>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Vdc1'
 * '<S154>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Vm1'
 * '<S155>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Vm2'
 * '<S156>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Vm3'
 * '<S157>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Vp1'
 * '<S158>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Vp2'
 * '<S159>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Vp3'
 * '<S160>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Dm1/Model'
 * '<S161>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Dm1/Model/Measurement list'
 * '<S162>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Dm2/Model'
 * '<S163>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Dm2/Model/Measurement list'
 * '<S164>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Dm3/Model'
 * '<S165>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Dm3/Model/Measurement list'
 * '<S166>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Dp1/Model'
 * '<S167>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Dp1/Model/Measurement list'
 * '<S168>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Dp2/Model'
 * '<S169>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Dp2/Model/Measurement list'
 * '<S170>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Dp3/Model'
 * '<S171>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Dp3/Model/Measurement list'
 * '<S172>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Two-Level Converter/Model/Power/Vdc1/Model'
 * '<S173>' : 'IBR_v1/Plant/Plant1/Plant Simulation/Vdc1/Model'
 * '<S174>' : 'IBR_v1/Plant/Three-Phase Transformer (Two Windings)3/Model'
 * '<S175>' : 'IBR_v1/Plant/Three-Phase Transformer (Two Windings)3/Model/Linear'
 * '<S176>' : 'IBR_v1/Plant/Three-Phase Transformer (Two Windings)3/Model/Linear1'
 * '<S177>' : 'IBR_v1/Plant/Three-Phase Transformer (Two Windings)3/Model/Linear2'
 * '<S178>' : 'IBR_v1/powergui/EquivalentModel1'
 * '<S179>' : 'IBR_v1/powergui/EquivalentModel1/Gates'
 * '<S180>' : 'IBR_v1/powergui/EquivalentModel1/Sources'
 * '<S181>' : 'IBR_v1/powergui/EquivalentModel1/Status'
 * '<S182>' : 'IBR_v1/powergui/EquivalentModel1/Yout'
 */
#endif                                 /* RTW_HEADER_IBR_v1_h_ */

/*
 * File trailer for generated code.
 *
 * [EOF]
 */
