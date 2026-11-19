# FPR32: the full raw-hinge population and a paid causal mixture

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Status: actual-law raw-hinge reduction with no gray removal, an all-order
full inverse-power kernel clock, and an explicit paid mixture correction.
The remaining native reserve-minus-endpoint estimate is OPEN.

RHI's raw-hinge source is global in the original field. Its observation
functional contains W itself, not an immutable bit. Hence its full
population need be stopped only at the true source-box exit. This removes
all gray and opposite-gray receiving debits. A separate observer refinement
below fills LHE6 at every 0<sigma<2: a small polynomial causal component
regularizes the inverse powers of the soft causal kernel. The mixture's
extra endpoint is retained and paid, rather than assigned a nonexistent
single-generator semigroup identity.

## 1. Exact sources, same law, and global loss

Complete sources read are:

- RHI28, `../../2026-11-17-evening-continuation/notes/receiving_raw_expanded_hinge_native_drift_and_true_exits.md`,
  blob `7b8cb6108da54d0dbe763823c233e2c02f381f58`, and its audit
  `d8097c88e0ec4f3275ecc2d448f3566360e0f30e`;
- RAH32, `native_raw_hinge_curvature_and_endpoint_test.md`, blob
  `76d42e6b4b5b5b293dc52360addcb9c0d4610fbc`, and its audit
  `f125d821835111dade0e0a57d637b0efbc9b0f43`;
- CMM32, `receiving_centered_hinge_moments_and_raw_optimizer_boundary.md`,
  blob `42a830b2fbd09a3a6ce4c9d78db1fc79f3233988`;
- LHE32, `receiving_live_hinge_causal_endpoint_and_fine_floor.md`,
  blob `043c043acf9133656bee73882514d2e01e59097a`;
- NPF31, `../../2026-11-18-late-continuation/notes/native_power_law_fine_floor.md`,
  blob `d44cd255e1b42db325046ea44cac471035b684b2`;
- AHB, `../../2026-10-30-window/current_ancient_horizon_curvature_budget.md`,
  blob `1f03dfed40ed048469ae409ca9921d6bc36be82c`;
- STC32, `alternative_soft_tempered_causal_log_kernel.md`, blob
  `b6bc8cd06a7b3428bcdbbf7f2278c0a88e8d29ce`, independently audited
  in `native_audit_soft_tempered_causal_log_kernel.md`, blob
  `6effb67ad4b72e054f5b62e0d5daab10b97b2d48`.

NPF/FGH already use a fast kernel plus a small polynomial component
to control inverse powers. The new observer step here is the mixture
of two ACTUAL causal kernels and its explicit unequal-endpoint ledger.
The underlying mixture idea is not claimed as new.

At fixed alpha and classical stage j keep the original common CPB
folded law, original raw W_j, and complete original receiving values.
Write its actual row q_j and error as

    lambda/2<=q_j<=Lambda+lambda/2,
    e_j(t)=h_j(t)+O_H(alpha^2),
    T=partial_t+v.grad_x,
    nu(dw)=|w|^(-d-sigma)dw.

Use ONLY the actual source-box exit tau_j. Let mu_j,t be the whole
unnormalized phase population on `{t<tau_j}`. No initial tag is needed
by the functional, no gray trajectory is removed, and no particle is
relabelled after an observation. The same actual law and stop serve
all prospective terminal times.

For every decision a in `[-eta,delta+eta]`, subject to RHI5, put

    A_a(W)=delta^(-1)dist(W,[a,a+1-delta]),
    l_a=c_Q A_a^Q,       c_Q=2^(Q-1),       Q>=3 integer.

RAH's global tail/central/Tanaka proof gives

    (T+L_qj)A_a >= R_a-e_j/delta,
    R_a>=c_h A_(A_a)>=0                             (FPR1)

at EVERY live sender, including the middle interval. It is not a
claim just on a near-bit branch. Thus there is no source reason to
stop this loss at a first-gray time. Its true receivers remain raw,
including those which cross either hinge endpoint or the central fold.

An optional HTF feedback inside its proved source-safe tube can use
this same full population: omit the gray flag from its proposal update
and keep the true box record. HTF's actual-law construction and pointwise
source reproof then apply, with its reduced positive source constant.
This optional statement concerns that tube only. ECF32's wider original-
curvature-maximizing row is a DIFFERENT law and does not inherit FPR1.

## 2. True box receivers and actual raw moments

On a fixed physical strip [0,H], the stable upper-row maximal estimate
and compact initial anchors give

    P(tau_j<=H)<=C_H R_j^(-beta),
    0<beta<min(1,sigma),
    |W_j|<=M_j<=C_H(1+R_j)^alpha globally.           (FPR2)

The first bound uses the actual Euclidean x and v maxima: `X'=V`
and the velocity beta moment give an x beta moment on the fixed strip.
It is not obtained by confusing the kinetic spatial root with the
Euclidean source-box radius. The raw bound holds at the literal exit
receiver, including an arbitrarily large velocity overshoot.

For the integrated unpowered Bayes risk, removal of one measure has
finite secant at most its worst admissible candidate loss, because
the minimum is monotone and each candidate depends linearly on that
measure. Since K is a probability kernel, the total box debit obeys

    D_box,j([0,H])
       <=E[ sup_a l_a(W_j(tau_j,Z_tau_j)); tau_j<=H]
       <=C_(alpha,Q,delta,eta,H) R_j^(Q alpha-beta)
       ->0,             provided Q alpha<beta.       (FPR3)

This argument is linear in the ONE actual receiving measure, so it
includes time atoms and diffuse continuous spatial exits. It does not
sum fractional powers of separate receiver masses. There is no opposite-
gray debit because no gray stop has been made.

AHB's two-anchor range bound uses only the initial moments, the actual
stable upper bound, and the deterministic sharp field. It holds on this
full CPB law without a fidelity assumption. Its NPF high-moment version
therefore gives, after j tends to infinity at fixed parameters,

    E O_*^k <=(C_H alpha k)^k,
             1<=k,       k alpha<=beta/2,             (FPR4)

where O_* is the actual maximum raw overshoot from [0,1]. The fixed-j
box contribution vanishes before k grows with alpha. The identical
upper-row/range proof applies to the optional source-safe actual law.

## 3. Two actual causal kernels with one common kinetic scaling

Take m=0 in STC and fix the same b,c>0 and scaling

    S_r=c diag(r^(1+1/sigma)Id_x,r^(1/sigma)Id_v).

Let K_r^s be its soft kernel with exponent
`0<a0<min(1,sigma)`, endpoint row

    b_r^s(w)=b exp[-(|w|/(c r^(1/sigma)))^a0].

Let K_r^p be STC's polynomial version with any fixed
`beta_p>2-sigma`, endpoint row

    b_r^p(w)=b(1+|w|^2/[c^2 r^(2/sigma)])^(-beta_p/2).

If a later actual feedback construction needs additional fixed kernel
moments, choose beta_p large enough for those moments at this stage.
Both kernels are genuine probability laws, have the same S_r scaling,
and separately satisfy

    [T,K_r^ell*]-partial_r K_r^ell*
                         =-L_(b_r^ell)K_r^ell*,  ell=s,p. (FPR5)

Their normalized densities p_s,p_p are smooth and strictly positive.
Their fixed-order relative derivatives are bounded. They have global
translation ratios of stretched-exponential and polynomial type,
respectively, by the full missing-packet proof of STC.

We need one elementary global comparison. The polynomial density has

    p_p(z)>=c_0(1+|z|)^(-N_0)                        (FPR6)

for some finite N_0. Indeed retain exactly one level-zero packet in
each separated slope band. The joint polynomial packet density is
at least a fixed multiple of `(1+|z|)^(-2P)` uniformly in those slopes,
by the bounded inverse of the two-mark map. The remaining independent
law has positive mass on some fixed compact ball. Convolution with
that compact submass proves FPR6, including all remaining components.

The soft density is bounded by every fixed polynomial power. To see
this directly, its bounded relative first derivative makes its value
comparable to its average on a unit ball; its moments of every order
then give `p_s(z)<=C_N(1+|z|)^(-N)`. Choose N=N_0. Thus

                         p_s<=C_0 p_p.              (FPR7)

For 0<epsilon<=1/2 define the probability mixture

    K_r^epsilon=(1-epsilon)K_r^s+epsilon K_r^p,
    p_epsilon=(1-epsilon)p_s+epsilon p_p.             (FPR8)

Its relative derivatives of any fixed order are bounded uniformly in
epsilon. Its logarithmic shift ratio in EITHER direction obeys

    |log[p_epsilon(z+u)/p_epsilon(z)]|
       <=min{C(1+|u|^a0), log(C/epsilon)+N log(1+|u|)}. (FPR9)

The first estimate holds for each component, after absorbing the
polynomial logarithm into the soft power, and hence for their sum.
For the second, use FPR7 to bound the numerator by C p_p(z+u),
the denominator below by epsilon p_p(z), and the polynomial ratio.
The estimate is uniform in the original base point z.

## 4. A full inverse-power clock, uniform after the native schedule

Fix ANY positive constants c_Q0 and B_mix, and set

    L=log(1/alpha),
    Q=ceil(c_Q0 L),       p=Q-1,
    epsilon=alpha^(B_mix).                           (FPR10)

For all sufficiently small alpha, there is a fixed gamma depending on
the declared kernels, structural upper row, d and sigma, but NOT on
the later fixed choices c_Q0,B_mix, such that

    p int q_j(t,z,w)
      [(K_r^epsilon(y-z-D0w)/K_r^epsilon(y-z))^(-1/p)-1]nu(dw)
                                                 <=gamma/r. (FPR11)

The integral is the full paired stable integral; in particular it
contains every original outer physical mark. The alpha threshold may
depend on c_Q0,B_mix. Neither constant is being required to be uniform
when these choices tend to zero or infinity in a later separate limit.

Here is the proof. Normalize w by `c r^(1/sigma)` and fix

                      1/sigma<eta_0<1/a0.

For normalized |u|<=1, the uniform first two relative derivatives
give uniform first and second logarithmic derivatives. Applying the
second derivative formula to `p_epsilon^(-1/p)` shows that p times
its paired relative second difference is bounded by `C|u|^2`.
The original row is even, so this pays the complete small-mark part
with the actual paired normalization. Its cost is C/(2-sigma).

For `1<|u|<=Q^eta_0`, the first bound in FPR9 has size o(p), uniformly
on that range. Thus `p(exp(ell_+/p)-1)<=2ell_+` for small alpha, and
the upper integrand is bounded by `C(1+|u|^a0)`. Its stable integral
is bounded by a constant involving `1/(sigma-a0)`.

For `|u|>Q^eta_0`, the second bound in FPR9 gives an upper bound

    C p (C/epsilon)^(1/p)
                int_(|u|>Q^eta_0)(1+|u|)^(N/p)nu(du)
       <=C p exp(2B_mix/c_Q0) Q^(eta_0(N/p-sigma)) ->0. (FPR12)

Here p eventually exceeds 2N/sigma and `eta_0 sigma>1`. This is the
only region where the polynomial floor is needed. The finite but
possibly large fixed factor exp(2B_mix/c_Q0) does not change the
limit. All negative outer pieces are integrable as well. Finally the
physical scaling contributes `c^(-sigma)/r`, proving FPR11.

A pure soft kernel would NOT justify this proof: its finite inverse
power can have an infinite full-stable outer integral. The small
polynomial component is a real part of this observer, not a deleted
tail or a formal kernel estimate.

## 5. The mixture's genuine extra endpoint is retained

The weight epsilon is fixed in physical time and observation age for
each fixed alpha. It has no time derivative. But the two endpoint
rows differ. Equation FPR5 gives the EXACT mixture identity

    [T,K_r^epsilon*]-partial_r K_r^epsilon*
       =-L_(b_r^s)K_r^epsilon*
          -epsilon(L_(b_r^p)-L_(b_r^s))K_r^p*.       (FPR13)

It is not the identity of a single birth row b_mix acting on its own
mixture density. The second term must be kept.

For the same actual full population define

    Q_a^epsilon=K_r^epsilon*(l_a mu_j,t),
    B_epsilon(y)=min_a Q_a^epsilon(y),
    E_epsilon(t,r)=int B_epsilon(y)dy,
    Q_a^p=K_r^p*(l_a mu_j,t).

Let a_y be an ACTUAL minimizer of the total mixture cost. The main
endpoint is the true nonnegative total decision regret

    E_b^s=int b_r^s(w)nu(dw) int dy
       [Q_(a_(y-D0w))^epsilon(y)-Q_(a_y)^epsilon(y)]>=0. (FPR14)

The remaining signed correction is

    D_mix=epsilon int dy
           (L_(b_r^p)-L_(b_r^s))[Q_a^p](y)|_(a=a_y). (FPR15)

No component posterior is substituted for a_y. Both actual receiving
losses and the same full source population are retained.

Because both endpoint rows are at most b, the normalized kernel's
relative second derivatives and probability mass give the full L1
bound

    ||(L_(b_r^p)-L_(b_r^s))K_r^p||_1<=C/r.

For `Z_*=1+eta/delta+O_*/delta`, the exact worst-decision inequality
is `sup_a l_a(W)<=c_Q Z_*^Q`. NPF's actual input moment proof gives

    M_Q:=c_Q E Z_*^Q<=C alpha^(-omega),
    c_Q(E Z_*^(2Q))^(1/2)<=C alpha^(-omega),          (FPR16)

where omega tends to zero with c_Q0 for fixed eta/delta and the other
declared constants. Therefore

                    |D_mix(t,r)|<=C epsilon alpha^(-omega)/r. (FPR17)

This bound uses an unconditioned ACTUAL raw input moment. It does not
transfer a centered-competitor moment to the actual output optimizer.
After integration over a fixed terminal strip and r>=r_f with weight
r^(-gamma), its cost is at most

                    C epsilon alpha^(-omega) r_f^(-gamma), (FPR18)

for fixed gamma>0. All constants retain the fixed terminal strip.

## 6. Complete physical current and improved genuine receiver ledger

The exact before-removal LHE3 identity holds with K_r^epsilon and the
FULL actual row q_j. Apply FPR1 and LHE's exact power Fenchel identity,
then FPR11. The positive reserve is

    Res_Q=int dy int mu_j,t(dz) c_Q K_r^epsilon(y-z)
       [Q A_(a_y)^(Q-1) R_(a_y)
            +int q_j F_Q(R_K,A_(a_y),A_(a_y)')nu(dw)]>=0, (FPR19)

where `R_K=K_r^epsilon(y-z-D0w)/K_r^epsilon(y-z)` and F_Q is exactly
LHE4's nonnegative power remainder. The true receiving value A'
is not replaced by zero on any gray or opposite-bit event.

At fixed j all signed terms pass from finite annuli using the smooth
classical field, the positive age floor, the full inverse-power bound,
and the subcritical raw growth. Positive terms pass by Fatou. If a
limiting reserve is infinite, the claim is about the joint finite-stage
face inequality and its liminf; it does not subtract two unrelated
infinities. The output transport vanishes by the standard growing
phase cutoffs, using the fixed-stage input moments and the kernels'
finite first moments.

CMM's centered decision and actual-optimizer Holder estimate apply to
this full population and to any probability K_r^epsilon. If
`8e C_H alpha Q/delta<=1/2`, then after the fixed-alpha classical limit

    E_epsilon<=1,
    int dy int mu K_r^epsilon c_Q A_(a_y)^(Q-1)<=2.   (FPR20)

The genuine source debit is thus at most `(2Q/delta)e_j(t)dt`.
There is no unproved raw optimizer L2 assertion here.

Combining the actual source, FPR13, and the true box removal yields

    (partial_t-partial_r)E_epsilon
       >=-gamma E_epsilon/r+Res_Q-E_b^s
                -|D_mix|-(2Q/delta)e_j-dD_box,j.     (FPR21)

An optional HTF source-safe posterior law adds its proved nonnegative
same-history gain, with its own explicit regularizer terms. No gain
from a different occupation law is imported.

## 7. Fine, coarse, and actual time faces

Choose the common law's initial phase measure as the fixed mixture of
the two exact native anchors. At fixed alpha, W_j at those anchors
converges to 0 and 1 as j tends to infinity. On a fixed bounded output
set and a fixed positive coarse-age interval, both soft kernel values
are bounded below. For any real u,

                   u_+^Q+(1-u)_+^Q>=2^(1-Q).

The actual bit candidate cost therefore has a fixed positive lower
bound after multiplication by c_Q, independently of Q. The expanded
decision interval cannot reduce this bound. The finite-stage anchor
error vanishes FIRST at fixed alpha,Q. Since the mixture has soft
weight at least 1/2, the coarse risk stays uniformly positive.

For the fine face put

    r_f=alpha^(sigma K),       delta=D alpha L,
    D=K/4,                    eta=C_M alpha L.       (FPR22)

As in NPF/LHE, retain latent phase `R_kin<=alpha^(-M)` and soft
normalized noise `|N|<=alpha^(-K/2)`. At a common output all retained
raw values have diameter less than 1-delta, by the exact sharp modulus,
and lie in `[-eta,1+eta]`, by the two-anchor range envelope. ONE
admissible interval therefore contains all of them and has literal
zero loss. This assertion involves every retained particle; it does
not assume that its original bit was retained.

The actual bad phase probability, the independent soft-noise tail,
and the whole polynomial mixture component are paid using FPR16:

    limsup_j E_epsilon(T-r_f,r_f)
      <=C[alpha^(M beta/2-omega)
           +alpha^(-omega)exp(-c alpha^(-a0 K/2))
           +alpha^(B_mix-omega)].                   (FPR23)

No gray error occurs. Removing the entire polynomial component here
is only a static upper estimate with its actual weight epsilon; that
component was kept in the current and its correction was paid in
FPR17--18. All approximation-box errors vanish first at fixed alpha.

The noncircular parameter choice is now explicit. Fix the two observer
profiles and their eventual clock gamma first. Choose K>0 so that

                         Wgt=sigma K gamma<1.        (FPR24)

Set D=K/4. Choose M with `M beta/2>2Wgt` and B_mix>2Wgt. Then
choose c_Q0>0 sufficiently small that FPR20 holds and
`omega<min(Wgt/2,(B_mix-Wgt)/2)`. The original RHI smallness holds
eventually since delta+2eta tends to zero. Also `4Q alpha<beta/2`
eventually, so every moment used above is within its true range.

After multiplication by r_f^(-gamma), every fine term in FPR23 and
the mixture correction FPR18 tends to zero. The actual source costs
`C alpha r_f^(-gamma)->0` by FPR24. The true box measure vanishes
FIRST in j, at fixed positive r_f, by FPR3. Both actual time endpoints
of each characteristic r=T-t remain in the integrated face identity.

This improves the gray-stopped raw-hinge ledger: the former opposite-
receiver O(alpha^(1/2-omega)) restriction is absent. The remaining
restriction Wgt<1 comes from the actual O(alpha) source, not from a
fictitious reception loss. It does not mean that an arbitrary fine
floor can be chosen after a classical limit.

## 8. What gate has actually been improved

For the one full CPB population just specified, the sharp contradiction
would follow from the single still-unproved estimate

    liminf_(j->infinity) int_(T1)^(T2) int_0^(T-r_f)
       (T-t)^(-gamma)[Res_Q,j(t,T-t)-E_b,j^s(t,T-t)]dt dT
                                                   >=-o_alpha(1). (FPR25)

For the optional HTF law its same-history gain is added and its
regularizer terms are retained. All other terms of this causal
mixture/whole-population reduction have been proved payable in the
declared order. Thus FPR25 has no unverified inverse-power kernel
premise, no omitted mixture endpoint, and no gray receiving debt.
The actual positive reserve still has to pay the actual endpoint.

This does not automatically pay ECF22. ECF's widened feedback was
constructed from an original-row curvature comparison, rather than
the CPB folded source or HTF's safe tube. Its raw hinges need a new
actual-law source proof before FPR1, FPR20, or this history can be
transferred there. Merely observing that both laws have the same
structural stable bounds would be invalid. The remaining comparison
must either stay on this full population or be rederived on ECF's
own history from its original-row identities.
