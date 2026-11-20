# Separate cohort full-height contact and honest history Markovization

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **DCC34**.
Status: proved extension of the OHC finite-stage experiment. The
rows for the two original cohorts may differ. This removes the
mixed source coefficient from its scalar contact condition and
permits history-dependent finite operations to be Markovized
separately within each cohort. It does not prove receiving contact
or the target theorem.

Complete inputs read: OHC34 **e38bb658a7c8500fd45cbc5ada16245785c23a00**;
corrected FHC34 **4e89321a2d1c99c9826a5cf43dd8fa05b2bf1a82**;
GST34 **fc831c5ac8fd45a437d35f9509c3c75beb07c7dd**;
FUC34 **c50776d3fe1dff006b6444cd5a4b4e6f7cd96149**;
DMC34 **cfc4389ba53194cf308f75f9b524cd23f92099f4**.
Prior separate-law construction: SFS32,
`research/2026-11-19-morning-continuation/notes/alternative_separate_forecast_first_exit_source.md`,
**504fa52392d61ce52a0a3d96ffe4b67ec7a01015**, and its complete
independent audit **2a883058844c9d7561bd2337c7f9b908a676627d**.
SFS already allowed distinct forecast rows. The new combination
here is the full-phase, full-height, large-upper-bound OHC ledger
and its per-cohort history realization. No novelty is claimed for
using separate auxiliary laws by itself.

## D1. Declare two actual laws before constructing either one

Retain exactly OHC's native fields plus coercive flight-frame term
F_i=H_i+P, the genuine native box stop, the wedge Omega_e,
chi=T_*-t, and the positive full-height allowance d. There is no
own-height killing. For each i separately choose an even row

    ell<=q_i(t,z,w)<=U,  ell=lambda/2,

equal to ell outside the same finite symmetric annulus A.
Each row may depend on the complete current phase z. Let mu_i
be its actual LIVE marginal with initial mass p_i. Their sum is
not asserted to be the law of one phase-only Markov process.
The only full-height constraint is

    C_F(q_0,q_1)=int_0^T_* chi sum_i int mu_i
                                (L_(q_i)-L_k)F_i dt <=d. (D1)

Every source and receiver in D1 belongs to that cohort's own
actual law. The original reference k is feasible for both.
The literal outside-annulus reference source is retained as in
FHC; at the finite classical stage choose its absolute value below
d/2 before removing it. No original W martingale, common-law raw
posterior, or conditional own-height resource is inherited.

## D2. The passive entropy and its absolute coefficient budget survive

At age h set a_i=K_h*mu_i, pi=a_1/(a_0+a_1),
T_0=pi^2, T_1=(1-pi)^2, phi_(i,h)=K_h^*T_i, and

    M(t,h)=int a pi(1-pi),
    Phi_i(t,z)=int_e^(H-zeta t) phi_(i,h)(t,z) dh.

All outputs use the same observer K_h. Differentiating each
forward equation and then the quadratic entropy gives the physical
current sum_i int mu_i L_(q_i)phi_i. Equality of q_0 and q_1
is not used in this chain rule or in the triangular transport
commutator. A constant subrow lambda_b=lambda/4 is nevertheless
common to both, so its full quadratic action A_0 is nonnegative.
The exact OHC/SWQ balance is therefore

    Initial+(1-zeta)Sloping+(lambda_b-b)A+Shape
                        =Fine-J_q+Sink,             (D2)
    J_q=sum_i int mu_i L_(q_i-lambda_b)Phi_i dt,
    b=lambda/8.

The true sink is the sum of the two literal exit measures.

One stronger form of FUC's coefficient estimate is useful here:

    (1/2)sum_i int mu_i int |delta_w^2 phi_(i,h)|nu(dw)
                                      <=A_0(t,h)+C M(t,h)/h. (D3)

For small marks this follows from the relative second derivative
of each positive phi_i. For large marks use
|delta^2 phi_i|<=delta^2 phi_i+4phi_i; after summing i the signed
large-mark integral is exactly its nonnegative common action,
bounded by A_0. Thus D3 does not require cancellation between
the cohorts. Integrating ages and taking the triangle inequality
gives the same bound for sum_i int mu_i |delta^2 Phi_i|.
Likewise FUC's lower bound holds for two positive bounded rows:

    sum_i int mu_i L_(r_i)phi_i >=-C C_r M/h
                        whenever 0<=r_i<=C_r.        (D4)

It follows separately from the positive incoming gain in each
colour. Consequently the original reference current obeys

    J_ref >=(ell-lambda_b)A-C Lambda Bulk,           (D5)

with constants independent of the auxiliary U.

## D3. Actual finite-stage realization and a pure source potential

For a candidate live pair, retain the output cutoff, padding,
positive fine age and strictly convex row penalty of GST. Maximize
the frozen linear objective J_q subject to D1. There is still
only ONE nonnegative scalar multiplier tau. On the disjoint union
of the two source spaces its residual is

    R_i(t,z,w)=delta_w^2 Phi_i(t,z)
                                 -tau chi(t)delta_w^2 F_i(t,z). (D6)

No raw phase label posterior occurs in D6. The exact scalar support
formula, including the outside reference term C_ref, is

    D=J_ref+inf_(tau>=0) {tau(d-C_ref)
       +(1/2)sum_i int mu_i int_A
           [(U-k)(R_i)_+ +(k-ell)(R_i)_-]nu dt}.    (D7)

This is merely the interval support function on two disjoint
measure spaces with one linear constraint. The same clipping
and scalar monotone root as GST gives its finite penalty selector.
The height coefficient delta^2 F_i is now a deterministic field;
only the output tests depend on the candidate pair.

GST's positive compact mild map applies component by component,
with uniformization rate (U-ell)nu(A). The two outputs remain
coupled through their tests and scalar multiplier, but this does
not alter continuity or compactness of that map. At a fixed point
freeze q_i separately. Each finite-rate perturbation of the killed
constant-ell baseline has its own ordinary interlaced Markov law;
uniqueness of its linear killed mild equation identifies mu_i.
This is a pair of actual laws, not an assumed common-law mixture.

The scalar source bound and finite penalty errors rederive OHC's
stopped occupation and box-exit bounds on this NEW pair. Its good
core classifier uses only the common deterministic native fields,
so OHC's Bulk and Fine estimates also hold. Combining D2, D5 and
D7 exactly as in FHC gives

    (ell-b)A+(d/2)tau+S+Initial+(1-zeta)Sloping+Shape
                         <=Fine+Sink+C Lambda Bulk+eta. (D8)

Here S is the nonnegative support integral at the chosen multiplier.
Thus A,tau,S and the individual absolute coefficient budget D3
are uniform in U and in OHC's allowed native fine-age regime.
In particular,

    sum_i int live_mu_i int_A (R_i)_+nu dt
                                      <=C/(U-Lambda). (D9)

Formally writing Psi_i=tau chi F_i-Phi_i, D9 controls the actual
source integral of [delta^2 Psi_i]_-. It is not a pointwise or
receiving-node assertion, and the potentials/actual carriers may
change with U. Those limitations are identical to OHC's except
that the mixed-posterior obstruction has been removed.

## D4. Exact Markovization of a finite history operation, per cohort

The following finite-stage fact is independent of the selector.
Fix i and any predictable history-dependent row q_i^hist in
[ell,U], even in w and equal to ell outside A, on an actual
constant-baseline plus finite-proposal path construction. Its
history can include a private initial randomization, tree stage,
timeout, or completed-operation flag. Stop at the same true box.
Let mu_i be its live phase marginal, and define on its live
space-time measure

    qbar_i(t,z,w)=E[q_i^hist(t,w)|t<tau_box,Z_(t-)=z,I=i]. (D10)

Use a jointly measurable conditional expectation on
dt mu_i(t,dz)nu|A(dw); it preserves the bounds and evenness.
Its value off that source measure is immaterial and can be ell.
The martingale problem gives the killed linear forward equation
with row qbar_i, including the literal outgoing receivers.
For this frozen Borel row, bounded finite-rate perturbation of
the killed constant baseline has a unique mild solution in finite
measures. One proof is its convergent interlacing expansion, or
Gronwall applied to the total-variation difference. Hence its
ordinary state-only Markov realization has exactly the same live
marginals mu_i. Its actual exit measure is also the same. Jump
exits follow directly by conditional compensation. For all exits,
including continuous transport-boundary exits, stopped Dynkin
against compact smooth space-time tests determines the exit
measure from the common initial measure, live marginals and
generator occupations; these quantities have just been matched.

For every integrable deterministic field f_i(t,z), the complete
linear source occupation is preserved:

    E int_live (L_(q_i^hist)-L_k)f_i(t,Z_t)dt
             =int mu_i(L_(qbar_i)-L_k)f_i dt.        (D11)

Time weights such as chi may be included. The subcritical growth
of the full F_i makes its outer mark action integrable at each
finite stage; small marks remain under the original paired
classical convention. Applying D11 to the actual backprojected
tests also preserves J_q, since those tests depend only on the
already preserved pair of marginal flows. Therefore the complete
entropy, source, and true-sink ledger is unchanged.

Perform this separately for i=0,1. It does NOT yield one common
phase row when the two conditional rows differ. A proof that
insists on a common row cannot use this result by suppressing I.
No general Markovian projection theorem or limiting-path
existence is needed: the finite annulus and actual interlacing
give a direct bounded-perturbation proof.

## D5. What this permits, and the remaining finite-tree gap

D10--11 permit a small privately randomized fraction of one cohort
to execute a finite DMC tree, then follow a declared continuation,
and to be returned to the present separate-row control class
without losing its source or current occupations. All tree nodes,
actual box exits, timeout errors, and finite rates must still be
retained. There is no hard height stop in this experiment.

Two further assertions would be unjustified. First, the entropy
tests during a finite population operation are the tests of its
changing pair of marginals, not a frozen old Phi_i. Second, GST's
self-consistent frozen linear maximization is not a proof of global
optimality against arbitrary changes of the entire future flow.
Thus D9 plus D10 does not already imply DMC's receiving-node
contact inequality. A lawful finite population variation or a
compactness/closure argument on the actual controlled histories
is still required. This exact interface, with separate full-phase
rows and one paid height source, is the next research action.
