# Native scalar passage of the actual power-height rectangle

Date: 20 November 2026. Author: `/root/duality_bridge`.

Status: uniform-family corollary of the finite-classical rectangle. It
uses inequalities for real finite classical laws and scalar limsup/
liminf only. No limiting rough process, coefficient, Stein filtration,
or martingale representation is constructed or needed. The strict
signed history/coarse comparison remains open.

## N1. Exact native input and scope

The complete original-law sources were read at frozen main
`67f603ab7a78ef6122432a831a8f25b6057f6be6`:

- ZBU32, `research/2026-11-19-morning-continuation/notes/native_zero_birth_union_source_budget.md`,
  blob `13364903477669cc33c67f721b252a011b191c57`;
- ODP32 v1.1, `research/2026-11-19-morning-continuation/notes/alternative_original_drift_preserving_feedback_history.md`,
  blob `9edd85a43b8cd33bbb186cfeefc1c6de509875ac`;
- ZDH32, `research/2026-11-19-morning-continuation/notes/native_zero_birth_drift_preserving_exponential_history.md`,
  blob `5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78`;
- MAP29, `research/2026-11-18-morning-continuation/notes/native_marginal_anchor_barriers_asynchronous_path_ranges.md`,
  blob `e9f02d2a93d73c5b5c2eb4af031deccbac603d63`, and audit
  `a58028c2d0efe333b45b133ed3beffce84c4996d`.

Use the exact ZDH instantiation on its ODP actual row q_j: the original
W_j drift, rather than a chosen feature mass, is preserved. The immutable
initial bit I is only an analysis label; it does not enter the selector.
One may test a fixed existing ODP law by the power features below. No
optimization gain for a different functional is imported.

Fix a native alpha>0 and a physical horizon 0<T<=1/2. ZBU supplies the
actual globally nonnegative classical heights

    H_i,j=[i+(1-2i)W_j+G_i+E_j]/alpha,
    E_j=delta_j+2M_j[chi(v/R_j)+chi(x/R_j)],           (N1)

where W_j differs from the SAME sharp U_alpha by at most delta_j on
|x|,|v|<=2R_j, R_j->infinity, delta_j->0, and
`M_j<=C(1+R_j)^alpha`. The row q_j keeps the original drift up to e_j,
with e_j->0 on the true source box. Put

    A_j=A+(e_j+C M_j R_j^(-sigma))/alpha -> A,
    s_alpha=2exp(-c0 alpha)-1>0.

For every finite j before its TRUE source-box exit,

    (P+L_qj)H_i,j<=A_j,
    H_0,j+H_1,j>=s_alpha/alpha,
    H_I,j(0,z_I)<=2delta_j/alpha.                    (N2)

All full receiving values in N1 remain in L_qj. For a bounded honest
stop rho<=T wedge tau_j, ZDH5--7 give

    E H_I,j(rho,Z_rho)<=2delta_j/alpha+A_j E rho.     (N3)

The stable upper bound gives `P(tau_j<=T)<=C R_j^(-beta)` for one fixed
beta>0 in the inherited range. These are estimates for each ACTUAL
finite-stage law. Neither j-limit uniqueness nor a limit generator is
needed in the argument below.

Fix p>1, 0<k<1/p, tau>0 and a Gaussian amplitude b satisfying the two
finite-rectangle thresholds. Set g_i,j=(1+tau H_i,j)^(-p). The exact
finite-classical signed rectangle is
`duality_power_height_signed_rectangle.md`, blob
`3aa482f97817125853f450fc2328b3b786653d7f`. Its actual KW/germ and
intrinsic-clock proofs are the exact files cited there. If its proof
uses a bounded height cap, remove that cap at THIS fixed j,alpha and
positive lag window first. All resulting quantities below still belong
to this finite original law.

## N2. Uniform classifier on growing boxes, with true receivers

There is no need to discard an incoming spatial tail at a fixed compact
and then multiply that fixed error by an increasing logarithmic window.
Use the actual alive source box |x|,|v|<R_j/2. All senders lie there.
Let B_j^+ be |x|,|v|<R_j. At every z in B_j^+, the correction delta_j
in E_j cancels the possible approximation error W_j-U_alpha. The
nonnegative remaining cutoff can only increase H. Since G_i>=-c0 alpha
and both H_i,j>=0, with w_alpha=clip_[0,1]U_alpha one obtains exactly

    H_0,j>=w_alpha/alpha-c0,
    H_1,j>=(1-w_alpha)/alpha-c0                       (N4)

on B_j^+. The clipping preserves the UNIT native same-time modulus.
The constants in N4 and that modulus are independent of R_j and j.
Thus the same low/high-set classifier applies on these growing boxes.

On an original physical Q-mark the receiver changes only velocity. A
receiver from the alive sender box is outside B_j^+ only if
`|W_1|>=R_j/2`. On the literal normalized mirror carrier, E11 of
`duality_height_bridge_endpoint_classifier.md`, exact blob
`3a8436597b34cf9fcb7d5f9f0f3dd2e298701c33`, gives

    P_mir(receiver outside B_j^+)
                         <=C R_j^(-ell) r^(ell/sigma),
                  0<ell<sigma.                      (N5)

This is an estimate of the RETAINED tail, not deletion of receivers or
replacement of an exit by zero. It is uniform in the actual sender and
row. When integrated with the exact score carrier dr/(b r), its total
is at most `C b^(-1)R_j^(-ell)R^(ell/sigma)`, apart from the fixed
physical-time mass. A risk-log contributes at most the corresponding
harmless logarithm; it still vanishes as j tends to infinity. No fixed
uncontrolled incoming-tail mass is multiplied by log(1/epsilon).

For the frozen-incoming history there is no receiver-box tail. For the
actual arithmetic bridge, conditional Jensen transfers its feature to
the literal endpoint, so N4--5 apply exactly as in that classifier note.
No source estimate is conditioned on a future clock in this step.

## N3. A polynomial fine floor suffices for the unweighted rectangle

Fix any K>0. Set

    epsilon_alpha=alpha^(sigma K),
    Z_alpha=K log(1/alpha),
    R=exp(-sigma z0),                                (N6)

where z0 is fixed after the structural parameters and is above the
classifier's coarse threshold. For small alpha, epsilon_alpha<R and
`alpha Z_alpha<=c_f`. Thus the entire age interval lies in the proven
finite native logarithmic window. In particular no all-the-way-to-zero
age integral is used at a fixed alpha.

At the physical fine face the current features are tested through the
same Gaussian future-clock observer. Its scaled soft-noise moment and
N4 give, uniformly after the first j limit,

    Fine_alpha^psi
      <=C T[(1+tau Z_alpha)^(-p)+exp(-d Z_alpha)]
        ->0 as alpha->0.                             (N7)

The power feature therefore only needs logarithmic decay of the fine
face. The new rectangle has no adverse factor epsilon_alpha^(-gamma)
there, so polynomial alpha ages are sufficient. An exponentially tiny
fine floor is unnecessary. At each fixed alpha, epsilon_alpha is a
strictly positive number before j varies.

## N4. Both actual histories have a uniform numerical bound

Let `mathfrak h_p(z)=(1+tau z)^(-p)log(e+tau z)+(1+z)exp(-d z)`.
Fix psi(t)=exp(-gamma t). The actual and frozen incoming histories in
R16 satisfy

    limsup_j (H_act,alpha,j^psi+H_old,alpha,j^psi)
       <=(C/b) [int_0^T psi(t)dt]
                            int_z0^infinity mathfrak h_p(z)dz. (N8)

The constants retain p,k,tau,b and the original fixed structural tuple.
There is no lost inverse-b factor. N5 pays all receiver cutoff tails.
The integral is finite because p>1. Its dependence on z0 and the feature
parameters is retained; finiteness is not a strict communication bound.

One direct justification of the numerical limiting order is to first
integrate over [z0,Z_alpha] at finite j. The source lower barriers N4
are already exact there, and the only external receiver error is N5.
Then send j to infinity, and only afterwards alpha to zero. Tonelli or
monotone convergence applies to the explicit nonnegative certificate.
No convergence of the actual filtered bridge U_i,j is asserted.

## N5. Common past cores and the same actual coarse face

The raw conditional populations used for a coarse lower bound are the
own-bit subpopulations of the ONE common original law. They are not two
new laws selected separately for the estimate. Conditional on complete
clock, the original initial probabilities p_i>0 remain p_i by SLC5.

Uniform stable upper-row maximal moments keep each own-bit law in a
large FIXED phase box with probability at least 1-eta, uniformly through
T. True exits vanish as j grows. Choose eta sufficiently small relative
to min(p_i). Markov's inequality applied to the two conditional missing
masses shows that, on a common past-clock set of probability at least
1/2, BOTH raw conditional core masses are at least p_i/2. The core box
can be fixed before alpha and j because the anchors are normalized in
a fixed compact and the original row bounds are uniform.

The current own-height numerator on those cores is bounded by N3:

    J_j(t)<=2delta_j/alpha+A_j t.                     (N9)

The future-clock event is independent of these current heights. The
exact receiver/Jensen estimate and two-mark future event in
`duality_power_coarse_receiver_and_scale_gate.md`, blob
`36b1a461c0824f4f059e242860432b857ba2de07`, therefore give

    E_clock E_alpha,j(t,R)
      >=c 2^(-1/k)b^sigma R^(2+2sigma)
                      [1+C tau(2delta_j/alpha+A_j t)]^(-p). (N10)

The small future-event probability cancels from the receiver-height
DENOMINATOR; it remains in the numerator exactly as displayed. This
uses the current height at t, not a future physical height depending on
the selected clock. All constants include the actual common core size.
Integrating a physical interval of length comparable to R with
psi(t)=exp(-t/(4R)) yields

    liminf_alpha liminf_j C_alpha,j^psi
      >=c 2^(-1/k)b^sigma R^(3+2sigma)
                                      (1+C tau A R)^(-p)=:C_*. (N11)

Here R is fixed and sufficiently small, with R<=T. The estimate is a
conditional coarse theorem only if the original upper-row/core premises
are omitted; N2--3 and the uniform maximal bound above supply them for
the stated native ODP family.

## N6. Scalar limits of the complete signed rectangle

Take gamma=1/(4R) and fix R so that p tau A R<=1/8. For sufficiently
large j at each fixed alpha, `(gamma+p tau A_j)R<=1/2`. Let P_alpha,j
be the SUM of all favorable non-boundary reserves in R20:

    P_alpha,j=c_F F^psi+(delta/4)S^psi
                            +B_ent^psi+R_phys^psi>=0. (N12)

The actual total feature bound is
`M_alpha=1+(1+tau s_alpha/alpha)^(-p)`, tending to one. The physical
source residual is zero when N2 is used with A_j; there is no need to
replace A_j by A prematurely. Every true exit allowance tends to zero
in j, and an auxiliary past-clock stop can be removed at each finite
stage by its full crossing-mark Palm identity. Thus scalar limsup/liminf
in R20 give the rigorous necessary inequality

    (1/2)C_* + liminf_alpha liminf_j P_alpha,j
      <=2^(-1-1/k) R exp[-T/(4R)]
         +limsup_alpha limsup_j
             [C_act H_act,alpha,j^psi
                         +C_heat b H_old,alpha,j^psi]. (N13)

The favorable initial age face has only been discarded. All numbers on
the right are bounded by N8. The liminf reserves need not be represented
by a limiting process or source measure for N13 to be valid.

For an eventual strict comparison it is better not to split the signed
package. Define on each finite law

    D_alpha,j=C_act H_act,alpha,j^psi
                      +C_heat b H_old,alpha,j^psi-P_alpha,j.

Then the same argument yields the stronger bookkeeping form

    (1/2)C_*
       <=2^(-1-1/k)R exp[-T/(4R)]
                         +limsup_alpha limsup_j D_alpha,j. (N14)

A uniform finite-family upper bound for this SAME signed package would
be sufficient. No unrelated upper estimate on another process may be
substituted for its actual histories. N8 alone does not make N14
contradictory: the coarse/noise certificate limitation in the exact
coarse note remains.

## N7. A cap-first scalar variant, including Hellinger

The following limiting device is independent of a process limit. It
is useful when a finite-cap entropy has unbounded first variations as
M tends to infinity. Keep the actual row and path law frozen and use
rho_M(h)=Mh/(M+h). For p>=1, the uniform endpoint estimate is

    0<=F(1+tau rho_M(H))-F(1+tau H)<=d_M,
                         d_M=p/(tau M).              (N15)

For the arithmetic bridge, Jensen gives the useful direction WITHOUT
any uniform convergence of conditional mean heights:

    F(E[1+tau rho_M(H_post)|F_s])
       <=E[F(1+tau rho_M(H_post))|F_s]
       <=E[F(1+tau H_post)|F_s]+d_M.                 (N16)

Therefore every endpoint classifier above has only the extra wrong-
feature mass d_M. For finite k, its risk-log contribution is at most
`C d_M log(e/d_M)`. For Hellinger `E_H=int sqrt(n0 n1)`, the elementary
Cauchy--Schwarz estimate

    E_H<=sqrt(M_raw int min(n0,n1))

gives an extra `C sqrt(d_M)log(e/d_M)` instead. The full score/age mass
on [epsilon_alpha,R] is at most `C b^(-1)log(R/epsilon_alpha)` after
averaging the real future clock. Thus, at FIXED alpha, both cap errors
vanish as M tends to infinity. The Hellinger history requires p>2 for
its uncapped classifier certificate, exactly as in its local action.

At a fixed cap M on a shared carrier,
`1<=u_i<=1+tau M`, so Hellinger first variations are bounded by
`(1/2)(1+tau M)^(p/2)`. Consequently the TRUE exit charge is at most
`C_M R P(tau_j<=T)` and vanishes in j at fixed alpha,M and lag window.
No sum of square roots of individual exit masses is used. Cap source
bounds retain their favorable concave-height drift. Coarse lower bounds
only improve under cap. The physical fine/terminal faces converge by
N15 and the ordinary L1-to-Hellinger continuity bound. The combined
mass floor is literally

    1+[1+tau rho_M(s_alpha/alpha)]^(-p)

until M has been sent to infinity.

Hence, GIVEN the corresponding finite-cap Hellinger signed rectangle,
the legitimate scalar order is

    j->infinity at fixed alpha,M,epsilon_alpha;
    then M->infinity at fixed alpha,epsilon_alpha;
    only then alpha->0.                               (N17)

All favorable reserves may again be kept as sequential liminf numbers.
N16 supplies the history upper bounds and avoids asserting a uniform
arithmetic-bridge cap rate or identifying an uncapped limiting bridge.
N17 is a scalar interface for that finite-cap rectangle, not a claim
that its other source/face algebra has been proved in this note.

## N8. Exact remaining obligation

For finite k, the original finite-classical law, source cancellation,
true exit removal, fine-face vanishing and numerical native passage
have now been specified on the same family. The remaining research
question is the STRICT bound for D_alpha,j in N14, or a stronger actual
coarse construction which makes that bound available. A limiting rough
law or Markov Stein bridge is not an additional prerequisite for this
route. No unrestricted target conclusion follows from the current
absolute history certificate.
