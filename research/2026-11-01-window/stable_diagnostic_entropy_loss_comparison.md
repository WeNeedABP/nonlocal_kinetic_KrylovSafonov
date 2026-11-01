# Exact entropy-loss comparison: a strict positive-lag current is not a diagonal gate

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: exact same-pair comparison at positive base blur, with the ordered
base limit and boundary obligations retained. This records the obstruction
after RFE/SMC, PWT2 and the audited GHC cancellation.

## ELC1. Two observations of the same physical populations

Fix h, rational R, a positive base spatial blur, and a positive future lag
ell. Use PWT's physical old/recent populations and an independent future
observation clock. The auxiliary horizon/extension must be one already
permitted in PWT. Let index 0 denote the base observation and index 1 the
same observation followed by that future Gaussian observation, averaged
after forming its nonlinear entropy. Put

    F_i=int m_i psi(r_i), psi(r)=(1+r)log(1+r)-r,
    H=F_0-F_1>=0.

The notation at i=1 includes clock expectation. Let P_i be the FULL physical
relative-velocity current under observation i. Thus P_0 is the rational
current, whereas P_1 includes both rational and Gaussian relative-noise
fluxes. By GHC, replacing P_1 by the rational residual adds exactly the
same L_tilt-L_v that occurs in PWT; those terms cancel rather than supplying
an extra dissipation. The following balances use P_1 after that cancellation.

Write C_i for the physical state/collision contribution, B_i for
int S_tr,i log(1+r_i), O_i for the whole-source term
int S_all,i[log(1+r_i)-r_i], and D_i for int n_i log(1+r_i). The exact
physical balances are

    d_t F_i=P_i+C_i+B_i/h-D_i/h+O_i.                 (ELC1)

These equations may be read in their integrated positive-blur sense.
All source and death terms belong to the same physical populations.

## ELC2. Death loss has coefficient one

Define g(r)=r-log(1+r). It is convex, 0<=g(r)<=r, and

    D_i=F_i+G_i,   G_i=int m_i g(r_i).

Common-observation data processing gives

    J:=G_0-G_1>=0,       J<=N,
    D_0-D_1=H+J.                                    (ELC2)

Here N is the common recent mass. Subtract ELC1 and solve for the base
current. The exact identity is

    P_0=P_1+d_t H-(C_0-C_1)+(H+J)/h
                         +(B_1-B_0)/h-(O_0-O_1).    (ELC3)

The coefficient of H/h is exactly ONE and has the positive sign in this
upper-current formula. The nonnegative g-loss J does not improve it; it is
an additional mass-sized debt. This is not an artifact of replacing raw
logarithmic entropy by psi.

## ELC3. Source observation is paid, but does not change that coefficient

Rational source domination is preserved by the base spatial blur. PWT2
therefore gives, for every eta>0 after rescaling its parameter,

    B_1-B_0 <= eta H+C_eta mass(S_tr).                (ELC4)

RCC pays |C_i|<=C_R N, and |O_i|<=C_R N follows from whole-source domination.
Thus ELC3 implies

    P_0<=P_1+d_t H+(1+eta)H/h+C_eta/h+C_R N,          (ELC5)

where the mass terms are displayed as C_eta/h only when their stated
source/recent mass bounds have been imposed. No new lower bound for the
observed entropy has entered.

Suppose, for a physical-time band with its initial/terminal traces paid,
one also has a strict observed-current estimate

    integral P_1 dt <=epsilon/h integral F_1 dt+C/h,
    0<epsilon<1.                                    (ELC6)

Then integrating ELC3--5 yields

    h integral P_0 dt
       <=(1+eta) integral F_0 dt
          -(1+eta-epsilon) integral F_1 dt+C.         (ELC7)

For zero initial recent population, H(0)=0. The terminal contribution is
hH(T); the ratio cap and bounded recent mass bound it by
hN(T)log(1+1/h), which is uniformly bounded and even tends to zero under
the standard bounded-mass hypotheses. Otherwise the exact signed endpoint
h[H(T)-H(0)] must be retained. On an interior cutoff band the corresponding
cutoff-derivative term must likewise be kept and paid; ELC7 does not remove it
by naming a band.

RFE/SMC directly estimate the RATIONAL residual at positive lag. To use them
as ELC6, the Gaussian correction must first be accounted for as in GHC, or
one must separately estimate the full physical current (for example using
LTC with its paid moments and an explicit positive-lag Gaussian-score debt).
One must not silently identify these two currents.

For clarity, inherited DBP/LTC DOES give one paid positive-lag instance of
ELC6 for physical priors. Let Gamma_h be its full physical-flux squared
coefficient, averaged over retained past labels, so
E Gamma_h<=C[1+log^2(1/h)]. This coefficient concerns the physical priors
and is independent of the fresh future observation clock. GRF and Young
give at each fixed observation

    |P_1|<=epsilon F_1/h+epsilon(2N+M/e)/h
                                      +C_epsilon h A Gamma_h.

The future Gram bound E A<=C ell^(-b), b=2+2/sigma, therefore yields

    E|P_1|<=epsilon E F_1/h+C/h
                          +C_epsilon h ell^(-b)[1+log^2(1/h)].

Thus ELC6 holds, with its fixed physical-time mass bounds, when
ell>=c h^(2/b)[1+log(1/h)]^(2/b). This uses inherited old exponential
moments and recent second moments; the explicit complete-clock version
is recorded in `stable_diagnostic_labeled_velocity_moment_covariance.md`.
It is still a positive-lag estimate, and ELC8 below shows why its stronger
scale does not by itself close the physical gate.

## ELC4. Exact missing retention statement

The physical REG/RDG gate has the form

    integral F_0 dt <=h integral P_0 dt+o(1)

after the ordered spatial-blur removal at fixed h, with the same labels and
actual source. Combining it formally only AFTER those limits have been
justified with ELC7 gives

    (1+eta-epsilon) integral F_1 dt
                           <=eta integral F_0 dt+C. (ELC8)

This does not bound F_0. It permits the extra observation to destroy nearly
all of the divergent entropy. Even a strict positive-lag current coefficient
therefore leaves the physical gate unresolved.

A sufficient additional input would be actual entropy retention, on the same
family and at a lag where the current debt is paid,

    integral F_1 dt >=c integral F_0 dt-C,  c>0,      (ELC9)

uniformly through the ordered base-observation limit. Choose eta>0 small
enough that c(1+eta-epsilon)>eta; ELC8--9 would then bound F_0, contradicting
the singular-source entropy divergence. Another genuinely signed estimate
for the loss H could replace ELC9; no claim of necessity is made.

For each FIXED h, common-observation approximate-identity continuity gives
H->0 as ell->0. It gives no rate H=o(ell/h) uniform in h or base width.
The positive-lag estimates RFE/SMC require a much larger scale than an
arbitrarily chosen continuity lag. Selecting those two lags as if they
coincided would assume the missing retention/transfer theorem. The exact
coefficient-one cancellation in GHC and the finite frozen-cohort heat
primitive in PCP are consistent with this comparison, and do not pay ELC9.
