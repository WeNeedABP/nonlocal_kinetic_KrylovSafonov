# The original unclipped martingale pays a linear receiver deficit and an affordable trace scale

Date: 2026-10-29. Author: `/root/binary_current`.

**Status:** written actual-law auxiliary theorem; author reconstructed;
independent review requested. The exact unrestricted target is unresolved.

The full unclipped martingale is essential here. Optional sampling at
the ORIGINAL selected jump times converts a receiver deficit into a
terminal deficit weighted by a finite count. A count-entropy estimate
then gives a nearly linear bound without suppressing any jumps. This
improves the finite-alpha observation scale available directly on the
original law, rather than only after LSP's finite-channel removal.

## ORT1. Original-law assumptions and one fixed marked channel

Use MRP's sharp family on a fixed [0,T], with profile exponent alpha,
0<alpha<=alpha0<beta/4, 0<beta<min(1,sigma). Let

    M_t=u_alpha(-t,Z_t),       b_t=clip_[0,1](M_t),
    I in {0,1} immutable and retained in the martingale filtration.

The ORIGINAL M_t is a true square-integrable martingale. MRP gives

    sup_t E|b_t-I|<=C alpha,
    sup_t E dist(M_t,[0,1])^2<=C alpha^2,
    E sup_(t<=T)|Z_t|^beta<=C,                         (ORT1.1)

as well as the deterministic global overshoot estimate

    dist(u_alpha(-t,z),[0,1])
      <=C alpha[1+log(2+|z|)](2+|z|)^alpha.            (ORT1.2)

The clipped field retains the exact spatial modulus

    |b_alpha(t,x,v)-b_alpha(t,y,v)|
                  <=exp(C1 alpha)|x-y|^(alpha/(1+sigma)). (ORT1.3)

Mark jumps of the original process using the one fixed even density

    J(w)=j0(1+|w|)^(-d-sigma),       0<j0<=lambda/2,
    q=integral J(w)dw<infinity.                       (ORT1.4)

Its acceptance probability is J(w)/K_t(w), where K_t denotes the
full original jump density. The selected counting process N has
compensator q dt. Nothing is removed from the physical law. The
argument below also works for a state-dependent selected channel
of rate at most q, provided its receiver overshoots satisfy ORT3.2.

Independent marking preserves the original martingale in the enlarged
filtration. A continuous martingale part of M is allowed throughout.

## ORT2. A bounded-rate count against a rare bounded terminal variable

Suppose N_T is a counting variable from a process of predictable rate
at most q. For every theta>0,

    E exp(theta N_T)<=exp(qT(e^theta-1)).              (ORT2.1)

This follows by the stopped exponential-count martingale, or directly
by its compensator and Gronwall followed by monotone convergence.
It requires no independence of N from a terminal variable B.

For 0<=B<=1 and epsilon=E B in (0,1], set dQ/dP=B/epsilon.
Jensen applied under Q gives

    theta E_Q N_T
       <=log E_P exp(theta N_T)+E_Q log(B/epsilon)
       <=qT(e^theta-1)+log(1/epsilon).

Thus

    E[N_T B]
       <=epsilon[ qT(e^theta-1)+log(1/epsilon)]/theta. (ORT2.2)

The case epsilon=0 is immediate. Put L=log(1/epsilon) and, for
L>=1, choose theta=log(1+L). This proves

    E[N_T B]<=C_(qT) epsilon
           [1+log(1/epsilon)/log(e+log(1/epsilon))].  (ORT2.3)

In particular no square-root loss is needed. The logarithmic factor
comes from possible concentration of B on paths with many selected
jumps; no unproved decorrelation of the count and color is used.

## ORT3. Optional sampling gives the original linear receiver bound

Define the unclipped linear deficit

    d_t^u=I+(1-2I)M_t.

It is an exact martingale because I is in the retained initial
filtration. Let d_t^b=|b_t-I|. Then

    |d_t^u-d_t^b|<=dist(M_t,[0,1]).

Enumerate the selected jump times tau_j up to T. Optional sampling
and summation give the exact signed identity

    E sum_(tau_j<=T) d_(tau_j)^u
                              =E[N_T d_T^u].         (ORT3.1)

Both sides are integrable: N_T has bounded second moment, M_T is
square integrable, and the receiver overshoot bound below makes the
sum of absolute values finite. One can first truncate the count,
apply optional sampling at each stopping time, and then pass to the
limit. The event tau_j<=T is measurable at tau_j.

For the channel (ORT1.4), compensation and (ORT1.2) give

    E sum_(tau_j<=T) dist(M_(tau_j),[0,1])
       =E integral_0^T integral J(w)
          dist(u_alpha(-t,X_t,V_t+w),[0,1])dw dt
       <=C alpha.                                    (ORT3.2)

Indeed J has every moment of order below sigma, and the original
phase has the fixed beta moment. The logarithm in (ORT1.2) can be
absorbed into a smaller fixed power, uniformly for alpha<beta/4.
This also verifies ORT3.2 for CBR3's bounded-rate fresh-velocity
receiver channel: its receiving velocity density has a sub-sigma
moment, and the departure position has the original beta moment.

Moreover

    E[N_T dist(M_T,[0,1])]
       <=(E N_T^2)^(1/2)
                     (E dist(M_T,[0,1])^2)^(1/2)
       <=C alpha.                                    (ORT3.3)

Use (ORT3.1)--(ORT3.3) and apply (ORT2.3) to B=d_T^b, whose
expectation is O(alpha). With

    L_alpha=1+log(1/alpha)/log(e+log(1/alpha)),

the resulting ORIGINAL-law estimate is

    E integral_0^T integral J(w)
          |b_alpha(t,X_t,V_t+w)-I|dw dt
                                  <=C alpha L_alpha. (ORT3.4)

No clipped-color source has been omitted: the optional-sampling
identity is applied to u itself, and clipping is used only with the
explicit overshoot errors. No likelihood or new residual law occurs.

## ORT4. Original spatial classification at intermediate scales

Put p=1+sigma and define the common unit-velocity receiver mean

    m_alpha(t,x)=|B1|^(-1) integral_B1 b_alpha(t,x,a)da.

For |v|<=R, a in B1, the fixed J(a-v) is bounded below by
c(2+R)^(-d-sigma). Since I is binary, absolute averaging is exact.
Thus (ORT3.4) implies, for every R>=1,

    E integral_0^T 1_(|V_t|<=R)
               |m_alpha(t,X_t)-I|dt
                <=C(1+R)^(d+sigma)alpha L_alpha.     (ORT4.1)

The same ONE marked channel and the same original law work for
every R. The field m_alpha has the spatial modulus (ORT1.3).

Let Y_h be any independent phase observation noise with

    E|Y_h^x|^beta<=C h^[beta(1+1/sigma)].             (ORT4.2)

This includes the standard SFC copy. Additional observed noise
records, such as a copied covariance, can only lower risk: the
classifier below ignores them. Let D_alpha(t,h) denote the optimal
binary squared risk for I from this observation, with time observed
exactly.

For h=exp(-s), choose epsilon=alpha s/(16p). Assume
s>=S0 and alpha s<=p, so epsilon<=1/16. The level sets
m_alpha<=epsilon and m_alpha>=1-epsilon have separation at least

    delta_epsilon
       =[(1-2epsilon)exp(-C1 alpha)]^(p/alpha)
       >=exp(-pC1-s/4).                              (ORT4.3)

Use the nearest-level-set classifier, with the natural constant rule
when one set is empty. Its averaged error is bounded by

    C{(1+R)^(d+sigma)L_alpha/s+R^(-beta)}
               +P(|Y_h^x|>=delta_epsilon/3).

The last term is at most C exp(-c s) by (ORT4.2)--(ORT4.3), with
c=beta(1+1/sigma-1/4)>0. Choosing
R=(s/L_alpha)^(1/(d+sigma+beta)) when s>=L_alpha proves

    integral_0^T D_alpha(t,exp(-s))dt
       <=C[(L_alpha/s)^theta0+exp(-c s)],
    theta0=beta/(d+sigma+beta)>0,
    max(S0,L_alpha)<=s<=p/alpha.                     (ORT4.4)

This is an original-P estimate. It is distinct from LSP's stronger
fixed-s rate after suppressing J. It cannot be used to pass alpha to
zero with s fixed: L_alpha grows. Its useful feature is the much
smaller finite-alpha scale that suffices for a vanishing trace.

For example, for every fixed r in (0,1),

    integral_0^T D_alpha(t,exp(-alpha^(-r)))dt
                        <=C(alpha^r L_alpha)^theta0+o(1).

Even the choice s=L_alpha^2 gives a vanishing bound C L_alpha^(-theta0).
For each gamma>0 it also satisfies

    alpha^gamma log(1/h_alpha)
                   =alpha^gamma L_alpha^2 ->0.       (ORT4.5)

Hence this trace scale is affordable for every already proved
one-color current error of the form C alpha^gamma log(1/h_alpha).
The mixed between-tag current is not such an error and is not paid
by (ORT4.5).

## ORT5. The trace estimate also applies to the original unclipped color

Write R_u(t,h)=E[E(M_t|observation)^2]. Since M_t is the original
continuous state field evaluated on Z_t, its zero-noise boundary is
R_u(t,0)=E M_t^2. The trace loss is its conditional variance.

For bounded b_t and I, the difference of their conditional variances
is bounded in absolute value by 4E|b_t-I|. Replacing b_t by M_t
adds at most C alpha: Cauchy--Schwarz uses
E|M_t-b_t|^2=O(alpha^2) and the uniform second moment of M_t.
Consequently

    E Var(M_t|observation)<=D_alpha(t,h)+C alpha,

and (ORT4.4) gives

    integral_0^T [R_u(t,0)-R_u(t,exp(-s))]dt
        <=C[(L_alpha/s)^theta0+alpha+exp(-c s)].      (ORT5.1)

All objects remain on the same original unclipped martingale law.
The statement also holds for enhanced independent-copy observations
whose spatial marginal satisfies (ORT4.2). Thus it supplies a
quantitative finite-h cutoff choice in the actual reveal-rectangle
interface, whenever that interface uses such a reference observation.

It does not remove the reveal-defect boundary identified in ARE4:
even a uniform finite-h trace choice does not upper-bound the mixed
current by the sum of the small one-color currents. That separate
signed interior contribution remains explicit and unresolved.

## Exact dependencies

- `../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
  blob `24bf43568433987c8b6f000bae1ca60d227d8b25`, MRP1, MRP3,
  MRP5--7: exact original martingale, moments, overshoot and clipping.
- `../../limiting_spatial_label_partition_20261027a.md`, blob
  `fc5d60fc9df3e06617f88ccbd0804a31ef7549d0`, LSP2--3:
  fixed globally positive channel and level-set classifier geometry.
  The new receiver payment (ORT3.4) is proved on P, not imported
  from LSP's changed law Q.
- `../../standard_unrevealed_future_copy_balance_20261027a.md`, blob
  `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`: the standard
  independent kinetic copy and its moment scaling.
- `../../actual_branch_reveal_entropy_cancellation_20261026b.md`,
  blob `ff2fead31637853bb4174fe3162352e4591fc8cf`, ARE4--5:
  the separate trace-choice and signed reveal-boundary obligations.

The count entropy inequality and optional-sampling argument are
proved above. No external superposition, replacement generator,
or unverified Markov property is used.
