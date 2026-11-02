# The original profile has a paid trace at actual stopping clocks

Date: 2026-11-02. Author: /root/physical_response.
Status: complete auxiliary candidate; independent audit requested.
This uses the ORIGINAL continuous profile as a true martingale and actual
forward-adapted clocks. It supplies no new phase density or communication
lower bound. All values at atoms are the physical POSTvalues.

## SCT1. An exact optional-clock identity

Let F be a usual forward filtration, I an F_0-measurable binary variable,
and M a true square-integrable cadlag martingale on [0,T]. Let A be an
increasing adapted cadlag clock with A_0=0 and E A_T^2<infinity. For every
bounded optional process H, |H|<=1,

 E int_(0,T] H_t (M_t-I)dA_t
     =E[(M_T-I) int_(0,T] H_t dA_t].                 (SCT1)

In particular, writing eta=E|M_T-I|^2,

 E int_(0,T] |M_t-I|dA_t
     <= E[|M_T-I| A_T]
     <= sqrt(eta E A_T^2).                          (SCT2)

Neither formula uses a predictable-clock assumption. A may have jumps at
physical jumps, at continuous phase points, or at T. It is essential that
M_t, not an unsupported incoming or ordinary-state representative, appears
at each atom.

Proof. Adjoin an independent level parameter u>0 only for integration.
Let tau_u be the first time A_t>=u, capped at T, and J_u=1_(A_T>=u).
The reached flag is F_(tau_u)-measurable. Conditional optional sampling
and I in F_0 give

 E[J_u H_(tau_u)(M_(tau_u)-I)]
     =E[J_u H_(tau_u)(M_T-I)].

For the absolute bound use conditional Jensen instead. Integrating in u
and the Stieltjes inverse-level identity proves SCT1--2. First truncate
levels and bounded terminal variables; the right side of SCT2 is integrable
by Cauchy--Schwarz and supplies the final domination. A whole interval of
levels at an A jump is assigned to its actual posttime state. There is no
need for a universal process from arbitrary unsupported starting states.

The same identity applies to a difference A^1-A^2 of two such clocks by
linearity; the absolute bound then uses A^1_T+A^2_T.

## SCT2. Exponential clocks give a rare-error improvement

Suppose E exp(kappa A_T)<=K, for kappa>0 and K>=1. Decompose the terminal
error exactly as

 |M_T-I|=chi+delta,
 chi=|clip_[0,1](M_T)-I|<=1,
 delta=dist(M_T,[0,1]),
 d=E chi.

For 0<d<=1, the entropy variational inequality for the probability density
chi/d yields

 E[chi A_T] <= (d/kappa)[log(1/d)+log K].            (SCT3)

The overshoot is kept separately:

 E int |M_t-I|dA_t
   <= (d/kappa)[log(1/d)+log K]
        + ||delta||_2 ||A_T||_2.                   (SCT4)

The d=0 term is interpreted as zero. This does not clip the martingale
before optional sampling. Clipping appears only in the terminal bounded
error, while the true overshoot has its explicit payment.

If M_t=U_alpha(t,Z_t) is the exact sharp-profile martingale, MRP/STE give

 d<=C alpha,       ||delta||_2<=C alpha.

The original sharp pointwise overshoot estimate and a fixed spare power
of the stable phase moment prove the second bound; it is stronger than
the general terminal squared prediction error O(alpha). For a canonical
source clock C from FSC, kappa=1/4 and log K<=qT/2. Therefore

 E int |U_alpha(t,Z_t)-I|dC_t
     <= C alpha[log(e/alpha)+qT+||C_T||_2].          (SCT5)

The constant includes the fixed sharp-family moment constants. The same
conclusion for the actual source count N uses its ordinary exponential
count moment. For the signed clock N-C one may instead use FSC14's bound
E exp((N_T+C_T)/8)<=exp(c_0 qT), obtaining a single bound of the same order.
All constants are independent of microscopic radial complexity once this
finite source category and its rate bound q are fixed.

## SCT3. What this means for a source-phase trace

Now assume M_t=U(t,Z_t) for a globally defined continuous U, as supplied by
MRP and preserved by EPM. Put F(t,z)=clip_[0,1] U(t,z). Let

 beta_A(dt,dz)=E[delta_(t,Z_t)(dz)dA_t],
 beta_A^1(dt,dz)=E[I delta_(t,Z_t)(dz)dA_t],
 b_A=d beta_A^1/d beta_A.

These are ACTUAL clock sampling measures, including every postjump atom.
Conditional Jensen and clipping toward the binary interval give

 int |b_A-F|d beta_A
   <=E int |I-F(t,Z_t)|dA_t
   <=E int |I-M_t|dA_t.                             (SCT6)

Also, conditional-mean optimality gives

 int b_A(1-b_A)d beta_A
   <=E int (I-F(t,Z_t))^2dA_t
   <=E int |I-M_t|dA_t.                             (SCT7)

Thus the original profile supplies a quantitatively near-binary trace on
actual source and canonical-clock phase measures, even on phase sectors
singular with respect to ordinary dt Law(Z_t). It is not necessary to
choose an ordinary-state posterior version there. The clock posterior b_A
is defined by its own sampling measure.

For the prelimit ordinary age clocks C_h, FSC7 gives a uniform L2 bound,
so SCT2 and SCT6 give a uniform O(sqrt(eta)) trace payment. In the sharp
family this is O(sqrt(alpha)). No uniform exponential moment for C_h is
proved here, and no O(alpha) or O(alpha log(1/alpha)) prelimit trace is
claimed merely from their L2 bounds. The improved rare-error rate in SCT5
uses the CANONICAL compensator's additional exponential estimate.

## SCT4. A source-clock terminal-error pairing with the original U

Under FSC9, N and C have the same uncolored phase measure beta. For every
bounded Borel phase test phi, |phi|<=1, integrability in SCT2 implies

 E int U(t,Z_t) phi(t,Z_t)d(N-C)_t=0.

Apply SCT1 separately to N and C. It follows exactly that

 (beta_N^1-beta_C^1)(phi)
    =E[(I-M_T) int phi(t,Z_t)d(N-C)_t].              (SCT8)

This uses the ORIGINAL exact martingale without a differentiability premise:
U is only required to be continuous as a state profile and to yield that
martingale. No C2 generator action on U is inferred. The terminal pairing
uses a finite-variation clock score; it is not claimed to be a forward
martingale score. Its absolute exponential bound follows from N_T+C_T.
Consequently SCT4 recovers an O(alpha log(e/alpha)) colored-source error
on the sharp family while retaining the exact overshoot term.

FSC's alternative bounds through the binary information loss L, and SCB's
disjoint-source quadratic/KL budgets, can be sharper. SCT8 serves a different
purpose: it directly relates the actual source trace to the continuous U
whose microscopic modulus is needed in FMC/NBM.

## SCT5. Remaining interface

The theorem pays genuine source/clock evaluations of the original profile
and the terminal pairing with their color difference. It does not identify
b_A with an arbitrary ordinary Borel posterior at the birth state, nor turn
a frozen noisy readout into its chronological future continuation. Positive
observation-variance faces and the kinetic transport correction remain in
OVR/FPR. The trace estimate may be used with those exact balances; it cannot
be substituted for them or for a positive two-anchor information-loss bound.

Sources checked: MRP1, MRP5--7 in
../../sharp_profile_relaxed_martingale_realization_20261027a.md;
EPM in physical_exact_profile_extreme_selection.md; FSC frozen
7df7ac4fa129f15304f942725d401f7f0c3dc31b; BQC for the analogous actual
inverse-level sampling convention. The optional-clock proof above is
included in full and does not import a trace theorem.
