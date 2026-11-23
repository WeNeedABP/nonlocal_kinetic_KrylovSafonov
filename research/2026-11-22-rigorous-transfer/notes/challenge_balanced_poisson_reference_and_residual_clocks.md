# Balanced reference and residual clocks with full original resources

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **BPC35**.
Status: finite-stage constructive theorem; independent audit requested.

A widened residual row gives a simpler actual-law interface than a
negative-action stopping rule. At each physical birth choose a constant
residual row that nearly minimizes the original height's receiving
action. Run one exact constant-reference kinetic interval, then run that
chosen residual row with frozen calendar and position for the SAME amount
of operational time. Their combined source has a strict reserve for both
signs of the full paired curvature. Fixed-stage continuity pays the
splitting error; the sole incomplete terminal cycle is paid explicitly.

The total operational clock is at most 2T PATHWISE. The original terminal
height has budget H0+CT, up to arbitrarily small fixed-stage errors. The
whole operational occupation carries the full original curvature,
material action and native jump energy, while PFC's exact constant
reference physical intervals are preserved.

This is a new finite-law implementation of an old widened-Pucci reserve.
It does not give the missing communication theorem.

## 1. Antecedents and data

The widened paired-Pucci source reserve and a single common native row
already appear in FPR,
`../../2026-11-08-endpoint-communication/notes/pointwise_folded_pucci_row_native_realization.md`,
exact **7c1ff7b4ed5a69584c75f81e158f04698308def3**. That reserve itself is
not claimed as new. The complete original unbounded heights and true
receivers are HSC35, exact **0e8249ad3d1424af7cec8284c31d0acd452aa368**.
RNA35, exact **dcd23163a52aac8d39c89447eb11e44046027a61**, and PRR35,
exact **9861e7669b6f83a68d63b72edd59544cdb42fd6e**, construct other actual
reference/auxiliary decompositions and pay full native operational
resources. The Poisson forecast interface is PFC35, exact
**8121c9e8a2b3c58f6153797b55ca0bc294c2c4a8**.

Fix d>=1, 0<sigma<2 and one complete original F>=0, with the HSC/RNA
fixed-stage regularity and sub-sigma receiving growth on a calendar strip
0<=t<=T. Let

    Y=partial_t+v.grad_x,
    nu(dw)=|w|^(-d-sigma)dw,
    P=(1/2)int (delta_w^2 F)_+nu(dw),
    N=(1/2)int (delta_w^2 F)_-nu(dw),       W=P+N.

Assume the original continuous extremal source

    YF+lambda P-Lambda N<=C,       C>=0.                (B1)

As before, a classical original source `(Y+L_k)F<=C` for a measurable
increment-even row lambda<=k<=Lambda implies B1, and continuity extends
B1 from almost every source to the legal compact. No receiver symmetry
is introduced.

Fix constants

    0<c<lambda,       0<eta0<lambda-c,
    M>Lambda-c,
    eta=min(lambda-c-eta0,c+M-Lambda)>0.                (B2)

For example c=eta0=lambda/4 and M=Lambda+lambda/4 give eta=lambda/2.
The physical row is the constant c. The pure velocity residual rows lie
between eta0 and M. They are even in this all-order theorem.

Choose a finite family of constant even rows a_I, each equal to the full
eta0 stable floor plus a finite-rate symmetric excess on a finite mark
annulus, such that

    R=eta0 P-M N,
    R_J=min_I L_(a_I)F,
    0<=R_J-R<=e                                       (B3)

uniformly on the chosen live compact. The same finite annulus/partition
argument as HSC/RNA proves B3: the omitted small marks use fixed-stage
second derivatives and the omitted negative outer tail uses
`(delta_w^2F)_-<=2F(source)`. No actual stable tail is deleted.

Writing K=(Y+L_c)F, the reason for widening BOTH residual endpoints is

    K+R_J<=C+e-eta W.                                 (B4)

Indeed K+R equals
`YF+(c+eta0)P-(c+M)N`, and comparison with B1 leaves at least eta
times EACH of P and N. The upper widening M>Lambda-c is essential.

## 2. The actual paired-clock experiment

Use a bounded live phase box whose closure lies in the original source
domain, a strict original height guard F<H, and the terminal calendar T.
Every declared exit terminates the WHOLE experiment at its ACTUAL
receiving state and original F value. Complete terminal heights are kept.
There is no initial auxiliary action in this construction.

Generate an independent rate-1/h Poisson clock on CALENDAR time, extended
past T for calculations. At each live physical birth z_j=(t_j,x_j,v_j):

1. Choose the first residual action I_j minimizing L_(a_I)F at z_j.
   This choice is made BEFORE that interval's physical noise and before
   its unknown next Poisson length Delta_j.
2. Run the exact constant-c kinetic reference until the next physical
   Poisson observation, calendar T, or an earlier true exit.
3. If it reaches the Poisson observation live at t_j+Delta_j<T, freeze
   calendar time and X, and run the ALREADY selected constant residual
   row a_(I_j) for exactly Delta_j operational units, unless a true
   exit terminates the whole law earlier.
4. A completed residual interval returns to physical mode and starts
   the next cycle. No future physical clock length is inspected.

The residual duration is the just observed PAST physical duration.
The original source is not tested as a stopping rule inside either
piece. Only the actual whole-law guards may interrupt a piece.

There are almost surely finitely many physical observations before T.
Each held action is an explicit full stable floor plus a finite-rate
constant excess, so the experiment is constructed by finitely many
ordinary Levy pieces. No rough state-dependent infinite-activity
equation or limiting martingale problem is assumed.

Every completed auxiliary interval has the same length as its preceding
physical interval; the final auxiliary interval, if interrupted, is
shorter. Consequently

    U_aux<=t_terminal<=T,
    U_total=t_terminal+U_aux<=2T                      (B5)

on EVERY sample path. The actual full even row bounds are

    lambda_*=min(c,eta0)>0,
    Lambda_*=max(c,M).                                (B6)

The held row and its elapsed interval are ordinary recorded control
states. The process is not refitted after seeing the next physical noise.

## 3. Fixed-stage splitting errors

On the live compact, K, W, YF and the FINITELY many functions L_(a_I)F
are bounded and continuous, with their full receiving moduli retained.
Let B_stage bound their absolute values and let omega be a common
modulus. These quantities may depend on the classical stage and guards;
they will only determine how small h must be.

For a cycle of scheduled physical length s, before any true exit the
calendar and position displacement from its birth over BOTH pieces
is at most (1+V0)s, where V0 is the live velocity bound. The velocity
maximal estimate over the concatenated two constant rows gives

    P(sup_cycle |V-v_birth|>r | birth, Delta_j=s)
                                            <=C s r^(-sigma).    (B7)

The row I_j was fixed at birth. If desired, extend its two constant
pieces virtually after a true exit only for this displacement bound;
no source is evaluated at those virtual receiving points.

For each of the source/curvature/material comparisons below, the expected
integral of the difference between its ACTUAL live value and its birth
value is bounded by a constant multiple of

    T omega(r+(1+V0)a)
      +B_stage (T+h)h r^(-sigma)
      +B_stage (T+h)(1+a/h)exp(-a/h).                  (B8)

Here r,a>0 are arbitrary fixed-stage tolerances. To verify B8, condition
at a live physical birth on the fresh exponential length s. On s<=a
and the small-displacement event use omega. On its complement use B7
and the fact that the two pieces have total length at most 2s. The
second moment of an Exp(h) length is 2h^2. On s>a use boundedness and
`E[s 1_(s>a)]=(a+h)exp(-a/h)`. The expected number of live physical
births is at most 1+T/h. The good contributions use actual total duration
at most 2T. These facts give B8, including its long-age factor.

The family being compared can include |YF| and W, and the source on a
residual piece uses its HELD row I_j, not a new minimizer there. First
choose r,a small, then choose h small. Thus every required integrated
splitting error tends to zero at the fixed stage. There is no condition
alpha/h->0 and no old-law occupation transfer.

## 4. The sole unfinished cycle is paid

Let L_h be the largest FULL Poisson gap whose beginning is before T,
including the gap straddling T. Its elementary renewal bound is

    P(L_h>r)<=min(1,(1+T/h)exp(-r/h)),
    E L_h<=h[1+log(1+T/h)].                            (B9)

For the first inequality, count all Poisson gap beginnings before T.
Their expected number is 1+T/h, and the next gap is independent of its
past. Integration proves the second bound. Actual live cycle lengths
are a subset of these gaps.

Let J be the finite set of actual live physical births. For each such
birth retain its full scheduled Delta_j even if the experiment later
terminates during that cycle. Write

    S_j=K(z_j)+L_(a_(I_j))F(z_j),
    W_j=W(z_j).

Every completed cycle has exactly Delta_j time in each of its two modes.
There is at most ONE unfinished cycle: the one where the whole law exits
or reaches calendar T. Its unmatched constant-birth source allowance is
at most 2 B_stage L_h. Also, pathwise,

    sum_(j in J) Delta_j<=T+L_h.                       (B10)

Combining B8 with this single unfinished-cycle debit gives

    E F_terminal-H0
           = E sum_(j in J) Delta_j S_j + error_h,
    |error_h|->0                                      (B11)

at the fixed stage. The actual full terminal F value stays on the LEFT
side. Only a bounded original generator at the previous legal birth is
used to price the missing fraction of a cycle; the terminal receiving
height is never replaced by a bounded or fictitious value.

Stopped Dynkin is justified by the full sub-sigma receiving growth,
bounded live sources and U_total<=2T. One may first localize terminal
heights and pass by the same bounded-live-survivor/nonnegative-terminal
argument used in HSC/RNA. Uniform integrability of F^2 is not required.

## 5. Full height, curvature and signed material budgets

Since S_j<=C+e-eta W_j, B10--B11 imply

    E F_terminal+eta E sum_(j in J) Delta_j W_j
       <=H0+(C+e)(T+E L_h)+|error_h|.                  (B12)

The actual integral of W is at most
`2 sum_j Delta_j W_j` plus its vanishing B8 error: incomplete pieces
only shorten a NONNEGATIVE integral. Thus for every prescribed epsilon>0,
one may first make e small and then h small at the fixed stage so that

    E F_terminal+(eta/2)E int_0^U W du
                              <=H0+CT+epsilon.        (B13)

This retains the ORIGINAL source constant C; no auxiliary running cost
is added to it. The terminal height guard has failure probability at most
`(H0+CT+epsilon)/H`, and the deterministic clock B5 gives the usual
structural large-box failure bound.

The negative part of the combined birth generator is paid as well.
Because `(S_j)_+<=C+e`, B11 gives

    E F_terminal+E sum_j Delta_j (S_j)_-
                  <=H0+(C+e)(T+E L_h)+|error_h|.       (B14)

At each birth,

    |YF(z_j)|
       <=(S_j)_-+(C+e)+(c+M)W_j.                     (B15)

Indeed `YF=S_j-L_cF-L_(a_(I_j))F`, the two collision terms have
absolute value at most (c+M)W_j, and |S_j|<=S_j_-+C+e.
Use B8 to compare the absolute material derivative on both actual
pieces with the birth value, and B12/B14 to integrate B15. This proves

    E int_0^U [P+N+|YF|]du<=C_*(H0+T+epsilon).         (B16)

All constants in B13/B16, after the declared fixed-stage choices, depend
only on the structural tuple, C, and the chosen c,eta0,M. They do not
depend on the native exponent, derivatives, guards, finite library
complexity or h. The auxiliary material derivative YF in B16 is the
original field's value at that source; its calendar is actually frozen.
It is controlled by the same actual-history comparison, not by assigning
a material drift to the frozen process.

For the literal actual mode generator A_mode,

    |A_mode F|<=|YF|+Lambda_* W.

Thus B16 also pays its full absolute drift on the operational history,
as well as `|L_kF|<=Lambda W` for any original comparison row.

## 6. Full original native energy on every operational piece

Let G=exp(-aF), a>0. For each actual mode, with its actual calendar
activity and full row, the exact chain identity is

    A_mode G=-aG A_mode F+B_mode,
    B_mode=int [G'-G+aG(F'-F)]a_mode(w)nu(dw)>=0.        (B17)

Unlike the negative-action construction, auxiliary AF need not be
negative here. Its absolute integral is already paid by B16. Hence

    E int_0^U B_mode du
      <=1-E G_initial+a E int_0^U |A_modeF|du
      <=C_* a(H0+T+epsilon).                           (B18)

Full true receivers and all small marks are kept. Nonnegative
localization justifies B18. The usual scalar convexity inequality gives
`Gamma_(a_mode)(G)<=4 B_mode`; comparison with the positive lower row
in B6 gives the same bound for the ORIGINAL row k, with factor
Lambda/lambda_*. Paired expansion also gives

    P_G+N_G<=a(P+N)+B_1,       |YG|<=a|YF|,

where B_1<=B_mode/lambda_*. Therefore

    E int_0^U [P_G+N_G+|YG|+|L_kG|+Gamma_k(G)]du
                              <=C_* a(H0+T+epsilon).  (B19)

For native a=alpha/2 these are O(alpha). The constant-reference
physical law, the natural clock B5, and the original full operational
resources coexist in ONE finite actual experiment.

## 7. First-increment version below order one

When 0<sigma<1, make the substitutions of SBV35,
`challenge_subcritical_noneven_auxiliaries_pay_full_height_variation.md`,
exact **d84ab060fdaeb9c5f73197133430e0e19fbf6ac3**:

    P1=int(F'-F)_+nu,       N1=int(F'-F)_-nu,

and permit non-even residual rows in the literal UNCOMPENSATED convention,
with no additional finite-variation drift. The original PDE remains even.
Its source implies `YF+lambda P1-Lambda N1<=C`, so B4 holds with
W1=P1+N1 and the same strict two-sided reserve eta. The finite library
uses independent cells; its small-mark error is O(epsilon^(1-sigma)).

SBV's truncated-total-jump maximal estimate replaces B7, with the same
scale bound. Every subsequent splitting and terminal-cycle argument is
unchanged. Thus B13/B16 hold with first increments, and compensation of
the actual absolute jump sum gives

    E Var_[0,U] F<=C_*(H0+T+epsilon),
    E sup_(u<=U)F<=H0+C_*(H0+T+epsilon),
    E Var_[0,U] exp(-aF)<=C_*a(H0+T+epsilon).           (B20)

The order restriction and drift convention are essential. No such
first-increment assertion is made at sigma>=1.

## 8. Common native policy, PFC, and exact remaining scope

For two complementary native heights with F0+F1>D_alpha>2H, choose one
finite residual library for both. The current phase argmin identifies
the live own field. Select I_j from that field at the physical birth
and store it until the matched auxiliary interval ends. A receiver
changing the argmin already exceeds H in the old own field and is its
true exit; record that old own terminal height, exactly as in CHK35.
This gives one common extended-state policy without an immutable
initial-label control input.

Every physical interval is an uninterrupted constant-reference interval
between independent physical Poisson observations, except for true
termination. Every auxiliary is pure velocity, freezes t,X, has finite
expected clock, and uses no future physical clock length. Thus PFC's
Campbell observation and forecast formulas apply literally. For its
capacity test the all-order theorem has even rows; the sigma<1 version
uses SBV's checked non-even one-sided-power extension. TAR/OLC use the
same actual terminal-height and clock bounds, so their original
classifier budgets apply to this same law.

The fixed-stage order is explicit: fix guards and the original classical
field, choose its finite residual library, then choose the reference mesh
small enough for B8--B13. No uniform lower bound on h relative to alpha
or a graph width is asserted. No convergence to a rough feedback process,
uniform Feller estimate or source-law transfer is needed for the finite
resource theorem, and none is inferred from it.

The construction removes an avoidable source/clock implementation
obligation. It does not establish that opposite native fields create
the forecast holes or graph returns required by the separate geometric
clock tests, or that their actual spacetime occupations have positive
overlap. Those communication obligations remain open.
