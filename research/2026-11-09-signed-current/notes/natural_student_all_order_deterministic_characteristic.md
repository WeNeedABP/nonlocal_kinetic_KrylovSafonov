# Natural-Student deterministic-age balance at every stable order

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: NDC.
Status: **proved all-order characteristic legality and unchanged native
faces; no positive-current bound**.

DCA used ASC's separate signed commutator, for which a faster Student
with a finite first moment was convenient. On DCA's SAME-prior
characteristic that separate derivative is unnecessary. An exact output
shear cancels physical flight before expectation. The entire observed
law then has an L1 derivative given only by two collision convolutions.
This permits the natural Student observation for all `0<sigma<2`.

The output-shear implementation was proposed by `/root` after the
combined-characteristic observation; all signs and pairings are
reconstructed below. The inherited deterministic two-age identity
remains CAR/DCA, not a new theorem asserted here.

## 1. Same actual cohort and a natural velocity observation

Use DCA's exact first-source family, with observed birth coordinate s:

    M_c(ds,dz,di)=1_(a<s<b)ds B_(s,i)Q_(s,s+c)(dz).

Keep every future actual jump and the original immutable bit. Fix
`L_0<=L<=2L_0`, `b+2L_0<T`, and work on

    c=L-tau,       0<tau<L.

The original pointwise row stays increment-even and in
`[lambda,Lambda]`; the copy amplitude satisfies `0<A_0<lambda`.
Use the NATURAL fixed Student

    r_H(w)=c_(d,sigma) H^sigma
                  (H^2+|w|^2)^(-(d+sigma)/2),

    k_tau=g_tau*(D_-tau)#r_H,
    D_-tau w=(-tau w,w).                             (NDC1)

It has the sub-sigma moments and stable-tail domination needed for
DCA's source fine face, including when its first absolute moment is
infinite. A fixed sufficiently small `f_H r_H(w)dw` is reserved as
an actual additive subchannel. It is distinct from the product
receiving law r_b at the first source. No physical dynamics change.

The legality proof in Section 2 in fact uses only that r_H is a fixed
probability law. Its Student structure and the genuine subchannel are
used for the stated native face and relative oblique-generator
comparisons, not to bound an actual velocity moment.

## 2. Shear the COMPLETE observation before differentiating

Let

    E_tau(x,v)=(x+tau v,v),        D_+tau w=(tau w,w),
    Mtilde_tau=(E_tau)#M_(L-tau),
    ktilde_tau=(E_tau)#k_tau,
    Ptilde_tau=Mtilde_tau*ktilde_tau.                (NDC2)

The determinant is one. The output still records s; neither this
coordinate nor the tag is sheared. Bayes risk and all label losses
are invariant under this common invertible phase transformation.

The fixed observation noise becomes vertical:

    ktilde_tau=gtilde_tau*(vertical r_H),

    gtildehat_tau(xi,eta)
       =exp[-A_0 c_(d,sigma) int_0^tau
                                    |eta+r xi|^sigma dr].
                                                               (NDC3)

Hence its ENTIRE derivative is

    partial_tau ktilde_tau=A_0 L_(D_+tau)ktilde_tau.  (NDC4)

This equality holds in L1 on every strict positive-copy strip.
For bounded D_+tau, the second-difference estimate bounds the L1
norm of its right side by the L1 mass and two phase derivatives
of gtilde_tau, then convolution with the probability r_H. The
small marks and the full large-mark tail are both integrable.
No first moment of r_H occurs. The exact characteristic function
also gives L1 continuity and this derivative by the ordinary
positive-floor generator estimate.

For a compact smooth phase test f, compute the actual derivative
of `f(E_tau Z_(s+L-tau))`. The explicit shear derivative contributes
`v.grad_x f(E_tau z)`; decreasing actual age contributes its
negative through the original kinetic transport. They cancel
POINTWISE before integration against the actual law. The remaining
physical collision acts in direction D_+tau:

    partial_tau Mtilde_tau
       =- the pushforward of M_(L-tau)L_(q(s+L-tau)). (NDC5)

The coefficient is always evaluated at the actual source state and
actual time. No derivative of q or of a transition kernel appears.
The compensated full jump formula justifies NDC5 by a backward
free-flight test and localization. Only its bounded collision
remainder is integrated; its two separate transport derivatives
need not have finite expectation.

Convolving NDC5 with NDC3 and using NDC4 gives the exact L1-valued
observed equation

    partial_tau Ptilde_i
       =-Atilde_(M,i)+A_0 L_(D_+tau)Ptilde_i.        (NDC6)

Here Atilde is the full colored actual collision convolution at
oblique output increments D_+tau w. Explicitly, its integrand is
one half of

    q(s+L-tau,z,w)
       delta^2_(D_+tau w) ktilde_tau(o-E_tau z)

against the original finite cohort. Its L1 norm is bounded on
positive floors by `C M_(L-tau,i)(1)`. The same bound holds for
the reference term. Thus Ptilde has an absolutely continuous
L1 representative in tau on every such strip.

One can derive NDC6 directly with compact output integration tests:
insert their convolution with ktilde_tau into the actual backward
free-flight identity. NDC4 supplies the L1 parameter derivative,
and the kinetic transport cancels before expectation. This avoids
an unjustified separate convolution of an infinite-mean velocity
flux. The independent coordinate s is carried through by Fubini.

## 3. The full same-prior current and its signs

The binary perspective has bounded first derivatives and is
homogeneous of degree one. Apply its L1 chain rule to NDC6. If
utilde is the current posterior, the result is

    d_tau Risk(Ptilde_tau)
       =int Ptilde_tau(ds,do)int nu(dw)
          [2 Cov(I,q(s+L-tau,Z,w)|s,Otilde=o)
                                    Delta_(D_+tau w) utilde
           -(E[q|s,Otilde=o]-A_0)
                         |Delta_(D_+tau w)utilde|^2]. (NDC7)

Every coefficient remains attached to the original source state.
The linear term is increment-even paired. Positive-floor derivative
bounds for the genuine copy in the physical increment direction
make its small-mark pairing integrable; the full large-mark rate
is finite. The negative square retains coefficient lambda-A_0.

Undoing the determinant-one output shear changes D_+tau w back
to the pure observed velocity increment (0,w). Therefore NDC7 is
EXACTLY DCA8 along c=L-tau with the natural Student NDC1, for
EVERY `0<sigma<2`.

In particular, no separate absolute L1 assertion about
`y_v.grad_x k_tau` is required. For a natural Student at low sigma
that assertion may fail. The two individually rough derivatives
were combined BEFORE the entropy passage. This proof does not
license splitting them afterwards and assigning each a finite
integral.

## 4. DCA's two native faces are unchanged

The own-cohort canonical receiving energy is independent of the
analytic observation choice. The natural r_H is still a genuine
constant additive channel, so the exact argument in DCA9--11 gives

    int_(L_0)^(2L_0) Risk(M_L*vertical r_H)dL
                              <=4L_0 D+D/f_H.       (NDC8)

At the fine end, tau W tends to zero in probability for EVERY
fixed probability law of W, even when its first moment is infinite.
The genuine stable copy tends to zero, and the original continuation
is stochastically continuous at the relevant ages. The bounded
continuous estimator approximation therefore proves the same
LIMSUP fine face as DCA13.

At the coarse end, k_tau tends in L1 to k_L at positive L. For
NDC1 this also follows directly by dominated convergence over W:
translations of g_tau are L1 continuous, their differences are
bounded by two, and W is a probability law. Right continuity at
the TRUE source receiver gives the copied total-variation limit
to B C_L. Positivity and per-color tightness give the same positive
coarse floor as DCA15. No first moment is hidden in either face.

The entire characteristic remains before T. There is no cap atom,
new exit kill, or Campbell multiplicity. Consequently DCA16--17
remain the exact conditional signed-current criterion with this
natural Student at all stable orders.

## 5. Compatibility and the still-unpaid current

JGR6's relative bound `|L_(D_-tau)k_tau|<=C_H k_tau` is now
available for this observation at every stable order as an analytic
kernel fact. Its regularizing direction is the NOISE direction
D_-tau in the original coordinates, or vertical after the shear.
The physical collision direction in NDC7 is D_+tau after the
shear. They must not be identified.

NDC proves the legality of the SAME-prior DCA characteristic.
It does not by itself extend the separately split hidden-age GTR
formula to a natural Student at low sigma: that formula contains
prior differences and separate commutator pieces which may need
a different joint interpretation. Nor does NDC bound the physical
coefficient covariance in NDC7. A signed native estimate on the
finite-positive-age/zero-copy region is still the target interface.

## Exact sources and provenance

- DCA, `deterministic_first_source_ages_and_paid_copy_faces.md`,
  e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646; our matching audit
  `receiving_trace_audit_deterministic_source_age_faces.md`,
  1de557cebff63fc0238d28bca9280fe9c7369219.
- ASC, `all_order_signed_copy_commutator_and_gamma_two_entropy.md`,
  3507c1c689110942907dffb21754f356616a8fe1.
- TFV, `transported_fixed_velocity_observation_and_native_fine_face.md`,
  68c81526cb857e6d7cbc8a123e24260e9ea595f0.
- JGR, `signed_stable_commutator_same_gamma_prior_and_oblique_payment.md`,
  e6b9b6343f6c1e8cbc2a6dd952655fd29e34fde1.

The exact two-age geometry is inherited CAR/DCA. The new extension
is this joint output-shear proof allowing a natural stable-tail
Student without any first-moment assumption. The target remains open.

