# The two-source Student ledger on one unchanged native law

Date: 2026-11-09 UTC. Author: /root/scalar_endpoint.
Abbreviation: OSW.
Status: **original-law strengthening of the VSW interface; independent
audit requested.** The remaining coefficient covariance is not bounded.

VSW constructs a new native law by adding two small positive channels.
For its two PURE ADDITIVE channels, a cleaner implementation is
available: split them from the lower floor of one existing TSC law.
No physical likelihood or projective terminal-law change is needed.
This addendum preserves VSW's frozen proof and identifies the exact
changes required to use the same physical population at every copy
horizon.

## OSW1. The fixed law and its true channel decomposition

Let Q be ONE existing actual TSC law on [0,3], with immutable tag I,
the same continuous field U_alpha, and full predictable even row

    lambda_q<=q_t(w)<=Lambda_q.

Write F=clip_[0,1]U_alpha(t,Z_t)=F_0+M^F+B^F. Retain the original
native estimates

    sup_(t<=3) E_Q|F_t-I|<=C D_alpha(3),
    E_Q([M^F]_3+TV(B^F;[0,3]))<=C D_alpha(3),
    D_alpha(3)=O(alpha).                               (OSW1)

There is no change of Q in this note.

Use PSR's Student probability p_H^+ and its positive connecting
Pearson channel Gamma_H. Their full stable bounds are

    p_H^+<=C_p H^sigma nu,
    Gamma_H<=C_G H^sigma nu.

Choose fixed positive c_p,c_G satisfying

    C_p c_p+C_G c_G<=lambda_q/2.                       (OSW2)

For the VSW schedule

    H(tau)=epsilon_0 tau^(1/sigma)log(e/tau)^(-p),
    p sigma>1,

put f_p=c_p H^(-sigma), f_G=c_G H^(-sigma), with its fixed coarse
cutoff. Define the deterministic-in-mark density

    h_tau(w)=f_p(tau)p_(H(tau))^+(w)
                       +f_G(tau)Gamma_(H(tau))(w).

At each positive copy scale decompose the ACTUAL row as

    q_t(w)=k_(t,tau)(w)+h_tau(w)/nu(w),
    k_(t,tau)=q_t-h_tau/nu.                            (OSW3)

This is an identity of the actual incoming compensator. It gives

    lambda_r:=lambda_q/2<=k_(t,tau)<=Lambda_q.           (OSW4)

Both residual and source rows are even. All large marks remain in
the identity.

For any fixed diagonal L, one may mark the old Q jumps at physical
time s with the two disjoint acceptance probabilities

    f_p(L-s)p_(H(L-s))^+/(q_s nu),
    f_G(L-s)Gamma_(H(L-s))/(q_s nu).

Their sum is at most 1/2 by OSW2. Their rates in the full actual
incoming filtration are the deterministic f_p(L-s), f_G(L-s).
They are therefore genuine physical channels with the true
receiving state Z_s=Z_(s-)+(0,w), not auxiliary inserted states.

These flags do not change the path law. Their counts are locally
finite on every strict prefix and may have infinite total count
near L. No density involving those counts is used, and no extra
jump is created. The terminal path and the native field budget are
the already existing ones of Q.

## OSW2. Why the copy-dependent decomposition introduces no new current

Let mu_t be the actual Q phase/control/field distribution. At every
(t,tau) the two observations are simply

    P_0(t,tau)=mu_t*joint_copy_tau,
    P_1(t,tau)=P_0(t,tau)*_v p_(H(tau))^+.              (OSW5)

The physical mu_t does not depend on tau or on a diagonal label L.
Only the actual observations do.

The first-order forward equation uses the instantaneous generator
of q. Substituting OSW3 splits that generator into the residual
k_(t,tau) part and the two explicit positive channel parts. It
does NOT differentiate k_(t,tau). No derivative of a previous
physical protocol, likelihood, or selected population is involved.

This distinction does not authorize deleting a parameter derivative
in a later coefficient potential. If a new argument differentiates
a functional that explicitly contains k_(t,tau), h_tau, Gamma_H,
or their normalized receiving representatives, their actual tau
derivatives must be included. OSW concerns the generator identity
and VSW's risk/observation ledger, not such a later potential.

There is a useful exact covariance invariance:

    Cov(F_t,k_(t,tau)(w)|O_j)
                      =Cov(F_t,q_t(w)|O_j),             (OSW6)

because the subtracted h_tau(w)/nu(w) is deterministic at fixed
tau,w. The subtraction changes the coefficient of the negative
posterior jump square; it does not remove the linear coefficient
covariance.

## OSW3. Native live-field errors remain those of the original law

Use 0<A<lambda_r for the genuine joint-copy amplitude, and set

    delta=(lambda_r-A)/4,       A_*=A+delta<lambda_r.    (OSW7)

These are the replacements for the lower-row constants in VSW.
All its posterior notation and weight remain unchanged:

    r_j=E_Q Var(F_t|O_j),     r_0<=r_1,
    a(tau)=K epsilon_0^sigma log(e/tau)^(-p sigma),
    R=r_1+a r_0.

The original-row cross at each level is now the residual-row
cross for k_(t,tau). OSW4 gives the same constant-piece Young
bound, leaving the exact frozen current T_j with reference A_*.

The two channel parts of the live jump calculation are still

    -f_K E_Q int K_H(w)
                 [Delta_w u_j(O_j)-Delta_w F(t,Z)]^2dw,

for K=p^+ and K=Gamma. The actual field finite-variation term is
the ORIGINAL complete Q-law B^F. It is not replaced by a source
for the residual k_(t,tau) process, and no such residual physical
process is declared.

The nonnegative field jump energies satisfy the exact partition

    E int k_(t,tau)|Delta_w F|^2nu(dw)
      +f_p E int p_H^+|Delta_w F|^2dw
      +f_G E int Gamma_H|Delta_w F|^2dw
                =E int q_t|Delta_w F|^2nu(dw).          (OSW8)

Consequently every positive field-energy cost in VSW is bounded
by the original bracket in OSW1. The continuous bracket and
predictable BV terms remain included. Neither a source rate
times old fidelity nor a new-law transfer constant appears.

## OSW4. VSW's finite-debit conclusion now holds on Q itself

Choose K as in VSW13 and epsilon_0 sufficiently small using the
residual lower bound lambda_r. The same calculations give

    d_tau R <= T_1 d tau
        -(a f_p/4)D_p^0 d tau-(f_G/4)D_G^1 d tau
        +h(tau)R d tau
        +[g(tau)+C a(tau)/tau]a_F(t)d tau+dE_L,         (OSW9)

where

    int_0^(1/2)h(tau)d tau<infinity,
    a_F(t)=E_Q F_t(1-F_t)<=C D_alpha(3),
    int_2^3 E_L([0,1/2])dL<=C D_alpha(3).

Here T_1 is the full residual-k_(t,tau) current after the Student
observation, with its reference A_* below lambda_r. The less
observed current has already been paid by the CBR bound and
the integrable a/tau clock. The weight derivative costs a',
using r_0<=r_1, and its integral is finite.

The exact old-law initial tag masses and moments give the coarse
risk floor. The original Q terminal path and the same fixed-alpha
continuous field give the true fine risk limit. Therefore VSW28,
including its actual moving fine/coarse strips and retained source
penalties, holds with every expectation taken under this one Q.

The full receiving representation also holds with OSW4's residual
structural box. In particular PSR/HAR represent T_1, and the
retained f_G D_G^1/4 term combines with its finite mark remainder
exactly as in VSW30--31. The remaining coefficient covariance has
the invariant linear form OSW6 and is still unpaid.

## OSW5. A genuine rectangular interface is available

Since mu_t is independent of the copy horizon, the observation
populations OSW5 are now a single two-parameter family on a
physical-time/copy-time rectangle. Their distributional equation
uses D=partial_t-partial_tau in the usual sense. The explicit
H(tau) and a(tau) derivatives are already those retained in VSW.

Thus a later rectangular integration may use the actual two
physical-time faces and two copy-time faces of this SAME Q law.
There is no additional population-selection face from changing
a diagonal source likelihood. Such a rewrite must still keep
all four ordinary faces and any derivative of an additional
coefficient potential. OSW does not bound those new terms.

This sharper original-law interface applies to the two positive
additive channels used here. It does not retroactively change
the frozen claims or necessity of likelihood arguments in
other source constructions with different required interfaces.

## Provenance and next obligation

- VSW, vanishing_weight_student_native_ledger.md,
  83abcf0a852fb2d5de3db0c0ee7b8052f577771f: complete two-level
  calculation and source/scale/transport costs.
- PSR version 2, positive_student_pearson_source_and_receiving_row.md,
  b977412115d5499523cc2c73fcad1b98b5ebd48a: actual positive
  common mark law and full receiving remainder.
- PGT, student_pearson_weighted_transport_payment.md,
  42658aa4cde94cdd0dc7d3535fe2d06dadcc18ab.
- NBR, native_bessel_refit_finite_transport_debit.md,
  e7761ba4d18d6a289d76f0964aa4f490f88d4ea7.
- TSC/AHB supply the unchanged Q native law and budgets.

The concrete next task is a signed temporal estimate of the
remaining full receiving covariance on this SAME physical law.
A forward-action potential may now be built from the fixed q
action with the deterministic source subtraction kept explicit.
Its observation-scale, mark-weight, and physical-time terms
remain obligations; no finite upper bound is asserted here.

