# Actual source overlap for a row with a constant small-mark core

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: CSO. Version 1.
Status: WRITTEN AUXILIARY THEOREM; independent audit requested.
The unrestricted target remains unresolved.

## 1. Scope

Fix d>=1, sigma in (0,2), 0<ell<=L, H>0 and 0<epsilon<=1.
The common original row is even and satisfies

    ell<=q(t,x,v,w)<=L,
    q(t,x,v,w)=q0 on |w|<epsilon, ell<=q0<=L.          (CSO1)

It may be arbitrary measurable above epsilon. Use the explicit common
realization with additive symmetric compensated truncated stable noise
on |w|<epsilon and independent dominating Poisson proposals for ALL
|w|>=epsilon, at rate

    M_epsilon=L int_(|w|>=epsilon)|w|^(-d-sigma)dw
             =C_(d,sigma)L epsilon^(-sigma).          (CSO2)

Proposals are accepted with probability q/L at the actual state.
This has finitely many proposals on each finite interval. Future
acceptance may retain the prebirth record; the additive noise and
dominating proposal clock are fresh after the birth.

Use GSR's r(v)=c<v>^(-d-sigma), kappa(v)=c0 r(v),
a_*=int r kappa and r_*=r kappa/a_*. Its exact natural transform
has bounded potential |Vcal|=|L_q kappa/kappa|<=C_kappa, uniformly
over CSO1. Its genuinely marked reset has rate a_* and receiver r_*.
These are GSR inputs. The transformed row itself is not declared even
or constant on small marks.

After a genuine transformed reset at S=s and birth position x,
P^kappa_(s,x;u) denotes the spatial endpoint law at age u under the
SAME complete continuation. All later jumps and resets remain present.
The conclusions below are uniform in the full prebirth record.

## 2. Literal minorization and a common convolution kernel

Let S^epsilon have additive row
q0 1_(|w|<epsilon)|w|^(-d-sigma)dw and set
J_u^epsilon=int_0^u S_r^epsilon dr. Define the finite measure

    K_(epsilon,u)(A)=(1/a_*) E int r(v)kappa(v+S_u^epsilon)
                                  1_A(u v+J_u^epsilon)dv. (CSO3)

For u>0 it has density

    k_(epsilon,u)(y)=(a_*u^d)^(-1)
        E[r((y-J_u^epsilon)/u)
          kappa((y-J_u^epsilon)/u+S_u^epsilon)].          (CSO4)

For constants c_H,C_H>0 depending only on the fixed data,

    c_H<=K_(epsilon,u)(R^d)<=C_H,
    ||grad k_(epsilon,u)||_1<=C_H/u                      (CSO5)

uniformly for 0<u<=H and 0<epsilon<=1. To prove the lower bound,
E|S_u^epsilon|^2<=C H epsilon^(2-sigma)<=C H.
Choose fixed R_H with P(|S_u^epsilon|<=R_H)>=1/2.
On |v|<=1 and this event, r(v)kappa(v+S_u^epsilon) has a
fixed positive lower bound. For the upper bound use bounded kappa
and int r=1. For the derivative change y=u v+J_u after differentiating:
the L1 norm is bounded by

    [||kappa||_infinity ||grad r||_1+
     ||grad kappa||_infinity ||r||_1]/(a_*u).

No joint density or independence of (S_u,J_u) is required.

The actual minorization is

    P^kappa_(s,x;u)(dy)
       >=exp[-(M_epsilon+C_kappa)u]K_(epsilon,u)(dy-x).   (CSO6)

Indeed GSR's exact whole-prefix likelihood, comparing a transformed
birth r_* with an original birth r, is

    (kappa(V_(s+u))/a_*)exp[-int_s^(s+u)Vcal(r,Z_r)dr].

On the event of NO dominating proposal above epsilon in (s,s+u],
the original trajectory is exactly

    V_(s+u)=v+S_u^epsilon,
    X_(s+u)=x+u v+J_u^epsilon.

That event has probability exp(-M_epsilon u), independently of
the additive driver and initial velocity. Bounding the potential
factor below and integrating v proves CSO6.

This is an event of the full process; no tail is removed from its
generator. The event of no dominating proposal is not confused with
the event of no accepted jump. The reset labels need not align with
the above-epsilon proposals: the likelihood compares complete phase
laws after the given birth. Later marked resets are already included
in that phase law. No extra survival factor exp(-a_*u) is needed.

## 3. Actual source histories and native necessity

Let m_i(s) be the actual transformed spatial incoming marginal of a
selected color-i population. Define the actual reset-descendant measures
C_i(s,u) by SOT's Campbell identity, retaining source time s, actual
receiving velocity and ALL subsequent feedback. Then

    C_i(s,u)>=exp[-(M_epsilon+C_kappa)u]
                                    m_i(s)*K_(epsilon,u). (CSO7)

This is a same-law minorant in the class CSO1, not a deduction from
path closeness, weak convergence or a convenient reference occupation.

For any Borel theta(t,x) in [0,1], SOT's elementary common-part argument
and the actual reset count N_t give

    a_* int_J int_U (C_0(s,u) wedge C_1(s,u))(R^d)du ds
       <= E int_0^H N_t |theta(t,X_t)-I|dt.              (CSO8)

All source/age windows must satisfy s+u<=H. A selected subpopulation
only inserts its indicator in the left Campbell sum. At a common
receiving spatial point the color losses are theta and 1-theta, whose
sum is one. Each eligible birth is one of the events counted by N_t.

CSO7 concerns the complete phase continuation; it neither kills nor
projects exits. To use a stopped native field in CSO8, its actual
comparison with theta must retain the true exit value and exit error.
Such a native comparison is an additional input, not a consequence
of the minorization.

## 4. The inherited scalar striped array

Specialize now to d=sigma=1, the exact SOT/RFA setting. Use their fixed
profiles, stripe period tau^2, active mass omega and fixed gamma_i>0.
The actual initial spatial marginals obey

    ||m_i(0)-gamma_i(chi_i(./tau^2)/bar chi_i)E_tau||_1
        <=C omega tau,
    ||E_tau||_1=omega, ||E_tau'||_1<=C omega/tau.          (CSO9)

Assume this is the actual initial population with the same compact
initial velocity support used in SOT. This is the hypothetical native
extension premise there; RFA's frozen construction does not supply it.

The per-state GSR likelihood gives

    E^kappa 1_act |X_s-X_0|<=C_H omega s.                (CSO10)

Together with CSO5 this proves

    ||m_i(s)*K_(epsilon,u)-m_i(0)*K_(epsilon,u)||_TV
             <=C_H omega s/u.                           (CSO11)

The periodic mean-zero mask has a bounded primitive. Integration by
parts, CSO5 and CSO9 therefore give

    ||m_i(0)*K_(epsilon,u)-gamma_i E_tau*K_(epsilon,u)||_1
             <=C_H omega(tau+tau^2/u).                  (CSO12)

The derivative falls once on E_tau or once on k_(epsilon,u).
The new kernel contains the endpoint kappa factor and the truncated
stable displacement from CSO4. It has not been replaced by SOT's
additive full-Cauchy kernel.

Since E_tau*K_(epsilon,u) has mass at least c_H omega, there are
fixed eta_0,c_0,c_1>0 such that whenever

    0<u0<=c_0, tau+tau^2/u0<=eta_0,
    J=[0,eta_0 u0], U=[u0,2u0], (2+eta_0)u0<=H,           (CSO13)

the error from CSO11--12 is a small fraction of this common mass.
Thus, for all (s,u) in J x U where the Campbell measures are defined,

    (C_0(s,u) wedge C_1(s,u))(R)
        >=c_1 omega exp[-C_H u0/epsilon].                (CSO14)

Consequently

    E^kappa int_0^H N_t|theta(t,X_t)-I|dt
        >=c omega u0^2 exp[-C_H u0/epsilon].             (CSO15)

The source and age windows each contribute one factor u0. Constants
are independent of epsilon,tau and the number of array blocks.

## 5. Optimized cutoff cost, and the missing diagonal

Set u0=c_* epsilon for one sufficiently small structural c_*>0.
If tau->0 and tau^2=o(epsilon), CSO13 holds for small parameters and

    E^kappa int_0^H N_t|theta(t,X_t)-I|dt
                >=c omega epsilon^2.                  (CSO16)

Therefore a hypothetical CWF native extension with upper bound
C alpha+o_j(1) on the SAME receiving loss must satisfy

    C alpha+o_j(1)>=c omega epsilon^2.                   (CSO17)

It is excluded on a legal diagonal with

    alpha=o(omega epsilon^2),  tau^2=o(epsilon),         (CSO18)

after removing its classical error in the prescribed native order.
For fixed age u0 independent of epsilon, CSO15 instead has an
exponential cutoff cost. The polynomial improvement in CSO16 uses
actual two-time source geometry, not deletion of later noise.

CSO1--8 hold in every dimension and every stable order. If a corresponding
source-array argument establishes the analogue of CSO9--12 in another
setting, choosing u0 proportional to epsilon^sigma gives the analogous
integrated volume epsilon^(2sigma). No such additional array theorem
is asserted here; CSO16--18 are stated only in the scalar Cauchy setting.

MBA chooses rho after W_j's individual Hessian and delta after U's
individual Hessian. For its FINAL controlled row the relevant constant
core is delta, not rho. Nothing here supplies a lower bound on delta
relative to alpha or tau. One cannot optimize u0 and then silently
choose the classical cutoff to satisfy CSO18. Thus this theorem does
not close MBA or the unrestricted target.

For a genuinely product initial birth already satisfying a spatial
array condition, a single age integral gives a u0 rather than u0^2
volume cost. That is a different initialization premise and must not
be assigned to RFA's correlated phase array.

## 6. Provenance and next action

Exact sources read:

- GSR: research/2026-11-10-transport/notes/natural_ground_state_constant_reset_and_native_transfer.md,
  blob 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4;
  matching audit 5eb47ecbf978f31a926521f7955d11aacd89755c.
- SOT: research/2026-11-10-transport/notes/striped_source_two_time_overlap_and_actual_adjoint_gate.md,
  blob 4233cfef2560b0f52c927dea7247ef1f55dede41;
  matching audit 256a89b530804e9d48959ec4e0084e61dcb622b3.
- ANS: research/2026-11-10-transport/notes/native_adjoint_commutator_split_and_reference_error.md,
  blob 336f1067855d825b41fab7a7dab3a2e1499d31cd;
  matching audit f16866818bcabeee801f8f83c230aabf8766cbcc.

MBA's current-window row construction motivated CSO1. Its derivative and
native-work claims are not inputs to the proof: CSO1 is stated independently.

Next action: prove a native lower bound for an admissible constant-core
scale, or replace the no-proposal minorant by a mechanism surviving
arbitrarily small cores. The present overlap has an explicit and still
unpaid cutoff dependence.

No numerical experiment is claimed. During drafting the executor became
unavailable; the authoritative candidate is the exact Git blob uploaded
through the functioning repository connector.
