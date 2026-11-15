# The grouped native entropy current leaves one sender logarithmic defect

Date: 2026-11-15 UTC. Author: /root/spatial_trace.
Abbreviation: **SLC**, version 1.
Status: exact finite-rate grouped identity and paid native cross term;
independent audit requested. The logarithmic row-defect estimate below
remains open. No target resolution is claimed.

This note combines FCL and RBI without attempting to bound the two
potentially divergent incoming/sender rate entropies separately. Their
conditional-entropy balance returns a precise sender-only logarithmic
current. Its native field increment is paid by the already established
coordinate entropy, and the remaining operator has an explicit original-
even paired form. The calculation identifies what a further sign or
sector argument actually has to prove.

## 1. Exact law, fields and full source convention

Keep FCL's fixed native classical stage j, physical cutoff delta>0,
bounded hidden shear e, complete remaining-mark actual q^(g_e) law,
and literal ORIGINAL GSL source measures B_I weighted by rho_e(v_s).
All original birth coordinates, immutable labels, auxiliary shear and
terminal-anchor integrations are retained. We use the hidden-shear
coordinates Y=(X-(T-r)e,V+e) and, if a posterior is present, its static
noise coordinate C. Integrating C out leaves the raw currents below
unchanged.

Write the actual and reference natural rows as

    c_e(r,Y,w)=1_(|w|>delta)q(r,Y_x+(T-r)e,Y_v-e,w)
                                      g(Y_v+w)/g(Y_v),
    d_ref(r,Y,w)=1_(|w|>delta)q(r,Y,w)g(Y_v+w)/g(Y_v).

Both underlying ORIGINAL multipliers are even, with the same structural
positive bounds. Their difference need not belong to the native small
control ball. The reference row is observable in Y, but the actual
latent law is never replaced by its Markov projection.

Fix 0<eta<=1/4 and put chi=1-2eta. Let

    p_i=eta+chi P_i^(e,delta),
    h_0=eta+chi U_delta(r,Y),       h_1=1-h_0.

The native upper costs are pulled back by the inverse shear. Before
reward, on the actual law,

    dp_i=dM_i-chi dK_i,
    dK_i=J_delta(P_i)dr,
    (partial_r+Y_v.grad_(Y_x)+L_(d_ref))h_i=0.       (SLC1)

The last equation is interpreted by the bounded along-characteristic
integral construction at this finite physical rate. No spatial posterior
derivative is required. Every p_i,h_i lies in [eta,1-eta], h_0+h_1=1,
and p_0+p_1>=1.

Use the abbreviations

    R_i=h_(i,+)/h_i,
    Psi(R)=R-1-log R,
    L_eta=log((1-eta)/eta),
    D_raw(r)=E sum_i d(p_i|h_i),

where d(a|b)=a log(a/b)-a+b and + is the actual physical receiving
mark. All brackets below include the exact source/e/anchor averages.

## 2. Complete sender-logarithm identity

Define the full nonnegative native entropy and harmonic relative cost

    N_delta=<E int_s^T int c_e sum_i d(p_(i,+)|p_i)nu(dw)dr>,

    J_delta^H=<E int_s^T int d_ref sum_i
                              p_i Psi(R_i)nu(dw)dr> >=0.       (SLC2)

The remaining sender logarithmic row defect and native cross are

    C_delta^log=<E int_s^T int (c_e-d_ref)
                              sum_i p_i log R_i nu(dw)dr>,

    X_delta=<E int_s^T int c_e sum_i
                             (p_(i,+)-p_i)log R_i nu(dw)dr>,

    K_delta^log=chi<E sum_i int_s^T log(p_i/h_i)dK_i>.           (SLC3)

The exact identity is

    <D_raw(T)-D_raw(s)>
         =N_delta+J_delta^H-C_delta^log-X_delta-K_delta^log.
                                                               (SLC4)

All five quantities are finite at positive delta and eta. There is no
unidentified receiving posterior in SLC4.

For a direct proof write d(p|h)=phi(p)-p log h+h, where
phi(p)=p log p-p. The sum of the two h coordinates is one, so its
full generator vanishes. The native jump chain gives N_delta and
the loss -chi log p_i dK_i. Harmonicity of h for the REFERENCE row
implies, under the actual row,

    (D_0+L_(c_e))log h_i
       =int [c_e log R_i-d_ref(R_i-1)]nu(dw).       (SLC5)

The product formula for p_i log h_i adds the actual cross
int c_e Delta p_i log R_i. Its native loss combines with the first
loss to give -chi log(p_i/h_i)dK_i. Finally

    d_ref p_i(R_i-1)-c_e p_i log R_i
       =d_ref p_i Psi(R_i)-(c_e-d_ref)p_i log R_i.

This proves every sign and coefficient in SLC4. In particular the
positive row is d_ref in J_delta^H, while the native cross has c_e.

## 3. The native cross is paid at the legal logarithmic scale

BPE's scalar entropy Young inequality states that for positive a,b
and |t|<=L,

    |a-b||t|<=epsilon b(e^t-1-t)
                         +C_epsilon(1+L)d(a|b).                 (SLC6)

Apply this with a=p_(i,+), b=p_i and t=log R_i. The actual/reference
row ratio is structurally bounded. Thus for every fixed 0<theta<1,

    |X_delta|<=theta J_delta^H
                         +C_(R,theta)(1+L_eta)N_delta.          (SLC7)

This retains all actual receivers and both tails. It does not use an
inverse posterior probability or a physical cutoff rate.

Let d_delta be FCL's actual weighted own-bit source cost, and M_R its
weighted source mass. BPE/FCL give

    N_delta<=C_R ell(d_delta),
    ell(a)=a log(e^2 M_R/a),
    |K_delta^log|<=C_R L_eta d_delta.              (SLC8)

The native entropy bound is uniform in eta because affine clipping
contracts scalar relative entropy. The loss bound follows from
|log(p_i/h_i)|<=L_eta and the original conditional Bellman loss budget.

## 4. Source and fine faces give the exact remaining sector test

The raw source face uses the same common harmonic field U_delta and
the exact GSL source kernel. It therefore has the unchanged positive
coarse lower bound, with only the native own-bit error subtracted.
The terminal raw face is FCL14's actual full/cutoff fine transfer.
Writing

    Delta_delta=d+C_(j,R)M delta^((2-sigma)/2),

one obtains, after all exact source averages,

    <D_raw(s)>=c_0-C_R L_eta Delta_delta,
    <D_raw(T)><=C_R L_eta Delta_delta,              (SLC9)

where c_0>0 is the structural common-source entropy constant. No
upper estimate on the source face is used.

Combining SLC4, SLC7--9 gives

    c_0+(1-theta)J_delta^H
       <=C_delta^log
            +C_(R,theta)[(1+L_eta)ell(d_delta)
                                      +L_eta Delta_delta].    (SLC10)

For d=O(alpha)+o_j(1), the error tends to zero at the already legal
schedules L_eta=O(alpha^(-p)), p<1, in FCL's fixed-stage cutoff order.
Individual smoothness constants occur only in the disposable
Delta_delta approximation error.

A sufficient genuinely new estimate is therefore an UPPER bound

    C_delta^log <=(1-vartheta)J_delta^H+o(1),
             vartheta>0,                          (SLC11)

uniform in physical cutoff and native classical stage at the legal
scale. Choose theta<vartheta in SLC10 to obtain a contradiction.
SLC11 is OPEN. Neither small source error alone nor bounded original
row contrast is asserted to prove it.

## 5. How RBI cancels the incoming/sender entropy difference

When the FCL ordinary posterior is used, put

    u_i=E[p_i|Y,C],
    V(r)=E sum_i d(p_i|u_i),
    D_projected(r)=int m_r sum_i d(u_i|h_i).

Since h is observable, the conditional Bregman projection identity is

    D_raw(r)=D_projected(r)+V(r).                  (SLC12)

RBI's exact balance, before its inequality, is

    In_delta+Diss_delta+<V(s)>
       =Out_delta+<V(T)>+Cross_even+Loss_cov.       (SLC13)

Its Cross_even is paid by the original-even bounded score
log(a_i^0/u_i), and its loss is paid by the native loss budget. Adding
the conditional-entropy identity to the FCL projected ledger yields
SLC4. This is also verified directly by SLC5, so no cancellation of
undefined full-law quantities is needed.

In_delta and Out_delta can each have a nonzero leading small-mark
rate and need not be bounded separately as delta decreases. In
particular latent original q values can differ at a common ordinary
sender even when the native coordinates have tiny physical increments.
The subtraction in SLC13 must therefore precede any cutoff limit.
SLC4 and SLC10 retain the surviving sender defect rather than silently
removing either of those large positive terms.

## 6. Original-even paired form and limits of the current reduction

At a fixed actual original sender z=(x,v), set

    Y=(x-(T-r)e,v+e),
    b_orig(r,z,e,w)=q(r,z,w)-q(r,Y,w).

The signed multiplier b_orig is EVEN in w. Pairing both physical
marks gives the exact representation

    C_delta^log=(1/2)<E int_s^T sum_i p_i
           int_(|w|>delta) b_orig(r,z,e,w)
                              D_g[log h_i](r,Y,w)nu(dw)dr>.    (SLC14)

Here D_g is the full ground-centered increment in Y velocity, with
BOTH receiving ratios. It is not the unweighted centered difference.
The original state is held fixed in the multiplier; no receiver
symmetry is assumed.

For each mark one can also write

    log R_i=(R_i-1)-Psi(R_i).

Thus the entropy part of the logarithm is explicit, but the remaining
signed curvature term is p_i L_(b_orig)^g h_i/h_i. Harmonicity under
d_ref does not sign that DIFFERENT-row term. Integrating it in time
without retaining its full source and terminal faces just returns
SLC4. A pointwise sector estimate is not inferred from bounded contrast.

Likewise, regularity of a ground parameter e at the SAME original
state does not control a change of e at fixed observed Y: the latter
moves the original x,v state. A shear/anchor parameter substitution
must retain its anchor faces and the changed source weights. No such
unproved substitution is used in SLC14.

The next executable task is to test SLC11 using the actual native
harmonic/Bellman structure or the original folded selector, with its
full paired increments and literal sources. RBI has paid an additional
receiving-refit cross, but it has not supplied that missing sign.

## Exact sources and provenance

- FCL v1 `c660ddcf041cbbd39a7383a1761c5e98a535857f`, fresh audit
  `540c85143c4e219538c165671a4916a602a68ec5`.
- RBI v1 `9cac6d765e5de16cb2f9417efbdce98757891357`, fresh audit
  `2727a3b357dce7adb04076ef04c279bf4dbd084e`.
- BPE v1 `1ac81b413e41d63945a4085f73d8ab642060fa73`: complete
  coordinate entropy and the scalar mixed-jump estimate.
- NHC v2 `4f7a5da76af683eb3959ffb61adc3c0e83a65302`: the exact
  scalar entropy Young inequality at bounded log ratio.
- GSL v1 `03a0b2b480ae49193e12665f8cb1baeb61fc7044`: literal
  coarse/fine source geometry and original paired generator.

The sender-logarithm reduction was derived here and independently
reconstructed in messages by /root/lag_flux before this note was
frozen; that reconstruction is disclosed as collaborative checking.
Parent requested the grouped note after reviewing RBI. No independent
whole-note audit is claimed in this header. This file was created
through GitHub after the execution environment became unavailable at
2026-11-15 22:23 UTC; no unavailable shell computation is claimed.
Fixed research deadline remains 2026-11-16 00:37:22 UTC.
