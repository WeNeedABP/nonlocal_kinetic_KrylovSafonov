# Tilted annular preservation of the actual receiving weight

Date: 2026-11-21 UTC. Author: `/root/contact_current`.
Identifier: **TAR36**, version 1.
Status: exact auxiliary original-receiver estimate; independent audit requested.
No normalized current, native construction, or communication closure is claimed.

ARC36 proves that the same actual receiving weight approaches the sending
weight on every shrinking mark annulus. A bounded-output comparison follows
there by bounding the kernel ratio above. The estimate below instead keeps
the ratio in the positive incoming integral. A logarithmic derivative bound
then pays only a power of that derivative, even when the output is far away.

## 1. A finite-annulus concentration inequality

Let `A={r_-<|xi|<r_+}` in the d-dimensional mark space, where
`0<r_-<r_+<infinity`, and put `nu(dxi)=|xi|^(-d-sigma)dxi`.
Let `lambda<=k(xi)<=Lambda` and let r be positive and continuously
differentiable on a neighbourhood of the closed annulus. Suppose

    |grad_xi log r(xi)|<=L                                      (T1)

on that neighbourhood, with the following harmless precise convention:
the estimate also holds on line segments of length at most one sufficiently
small fixed annular thickness joining nearby points of the closed annulus.
An estimate on the whole ball `|xi|<=r_++1` is more than sufficient.
Define

    I_1=int_A r(xi) k(xi)nu(dxi),
    I_2=int_A r(xi)^2 k(xi)nu(dxi).

Then

    I_2/I_1^2 <= C(1+L)^d.                                  (T2)

Here and below constants may depend on the fixed annulus and the declared
structural row bounds. To prove T2 choose a maximum point xi_* of r on
the closed annulus. On its intersection with a ball of radius
`c/(1+L)`, the ratio is at least a fixed fraction of `r_max` by T1.
The annulus has a uniform interior-volume bound on all such balls,
including at either boundary. Since its stable density is bounded above
and below by positive constants, this gives

    I_1>=c r_max(1+L)^(-d),       I_2<=r_max I_1.

These two inequalities prove T2. No regularity of the row k is used.

## 2. The actual incoming integral

At one admissible sending history let H be finite, `g=g(H)>0`, and
`ell=sqrt(g)`. Use the original marked receiving law of ARC36 and its
finite physical square-root activity

    a=int E[(ell(Y)-ell(H))^2 | w] k(w)nu(dw)<infinity.       (T3)

The height Y is the actual receiver. Let `rho=h^(1/sigma)` and let
`r_h(xi)=B(z+(0,rho xi))/B(z)` for one positive frozen physical test B.
For a fixed-output Brier test this is exactly `K_post/K_pre`: its frozen
posterior factor cancels. Let I_1,I_2 use this r_h and the original
dimensionless row `k(rho xi)`.

The positive incoming integral on the physical annulus satisfies

    int_(rho A) B(z+(0,w)) E[g(Y)|w] k(w)nu(dw)
       >= (g B(z)/h) I_1
          [1-2 sqrt(h(a/g) I_2/I_1^2)]_+                 (T4)
       >= (g B(z)/h) I_1
          [1-C sqrt(h(a/g)(1+L)^d)]_+.                    (T5)

For T4 set `delta=(ell(Y)-ell(H))/sqrt(g)`. Pointwise in the mark,
`g(Y)/g=1+2delta+delta^2`. Discard only its nonnegative last term,
and use Cauchy--Schwarz on the actual mark/receiving-height product law:

    int_A r_h E[g(Y)/g] k(rho xi)nu(dxi)
       >= I_1-2 sqrt(I_2 int_A E[delta^2] k(rho xi)nu(dxi)).

Physical mark scaling bounds the last integral by `h a/g`. The incoming
integral is nonnegative, so its negative lower bound may be replaced by
zero. This proves T4, and T2 proves T5.

In particular, for any nonnegative finite auxiliary annular row b with
`b(rho xi)<=a_copy` and `a_copy<=lambda/4`, the same incoming expression
is at least twice the corresponding SENDING-g incoming integral against
b whenever the square-root error in T5 is at most one half. This is an
annular positive incoming comparison, not a comparison of two complete
generators. Outgoing terms, compensators, the height tangent, and other
marks are not removed by this sentence.

## 3. Hard-cap output range

For the exact hard-cap causal observer of CBF32 at its declared fixed
normalized intensity, HLS32 gives

    |grad log K_1(Z)|<=C[1+log(2+|Z|)].                     (T6)

The kinetic scaling of the physical velocity mark `rho xi` is a bounded
linear translation of the normalized noise variable. Thus on every fixed
annulus and its nearby segments, T1 holds with

    L<=C_A[1+log(2+|Z|)].                                  (T7)

The same statement holds in the exactly equivalent forecast coordinates;
one uses their actual bounded linear mark map. Consequently T5 is a
relative incoming comparison even on distant hard-cap outputs:

    relative error <= C sqrt(h(a/g)[1+log(2+|Z|)]^d).        (T8)

For every fixed M,N<infinity, this tends to zero uniformly on the declared
carrier `a/g<=M, |Z|<=h^(-N)` as h decreases to zero. In particular the
gain is not restricted to bounded normalized noise. It does not require
an unproved approximation of the actual receiving height by an optimizing
height, nor any convergence of the row itself.

## 4. A retained full-current excess

Use the double-exponential weight and the one-mark notation of JRC36:

    c=-g'(H)B(z),      F(Y)=B(z')g(Y)+cY,
    A_*=inf_(Y>=0) F(Y),      R(Y)=F(Y)-A_*>=0,
    Q=exp(1+epsilon H),      r=B(z')/B(z).

Write `M_h=sup_A (log r_h)_+`. JRC36's exact scalar minimum gives

    A_*/(g B(z))
       <= (Q+1)[log Q-1+log(1+M_h/Q)+1/e]
       =: Psi_Q(M_h)                                      (T9)

on this annulus. This bound follows from `-g'/g<=epsilon(Q+1)` and
the bound for the normalized scalar minimum; it includes the zero-height
boundary minimizer. Hence T5 supplies the following nonnegative excess
above the separate FULL original-row conjugate:

    int_(rho A) E[R(Y)|w] k(w)nu(dw)
       >= (g B(z)/h) {
           I_1[1-C sqrt(h(a/g)(1+L)^d)]_+
                  -Lambda nu(A) Psi_Q(M_h) }_+.             (T10)

Indeed `R(Y)=B(z')g(Y)+cY-A_*`; the middle term is nonnegative, T5
bounds the first, and T9 bounds the subtracted scalar minimum. The left
side is nonnegative, which justifies the outer positive part.

As in JRC36, apply the chosen conjugate lower bound to the FULL original
even row first, and retain T10 from its nonnegative excess. There is no
application of an even-row estimate to a noneven subtracted receiver
channel. This extraction can be performed at each output y with precisely
the original Brier posterior, before integration. All actual source and
receiver identities remain fixed.

For orientation only, the global normalized logarithmic Hessian bound of
HLC32 gives, with `s` the normalized vertical score,

    log r_h(xi)=s dot xi+O_A(1).

It follows by integrating over a fixed-width directional cap of the
annulus that `I_1>=c exp(c_A |s|)` for all sufficiently large `|s|`,
while `M_h<=C_A(1+|s|)`. Thus at any fixed finite H, and whenever the
activity error tends to zero, T10 retains almost all of the positive
incoming annular mass as `|s|` tends to infinity. This last statement is
about the displayed sender and the declared limits; it is not uniform
over h-dependent sending heights or normalized posterior carriers.

## 5. The exact unresolved localization

T8 improves ARC36's bounded-output estimate, but it still contains the
actual sending ratio a/g. Integrated finiteness of a alone does not bound
that ratio under the increasingly small Brier posterior. In T10, the
separate scalar-minimum cost also contains the actual sending Q; neither
Q nor a/g is replaced by a generic output moment. Even a favorable
pointwise limit at almost every ordinary source is insufficient to
normalize by D(h) without controlling concentration of the source/output
weights. No actual-law cutoff or stopping construction with its full
source and exit ledger is supplied here.

Likewise, this lemma does not establish compatibility of a native height
diagonal with the complete physical current construction. Whenever a
native gap is used in a later application, that remains a separate legal
carrier premise. TAR36 itself needs only the actual marked law, the
stated finite square-root activity, and the explicit observer bounds.

## Exact inputs

- ARC36 `particle_actual_receiver_annular_height_consistency.md`, blob
  `68bd1d02038f387a3ab02e8ad6e334d7c266a85e`; audit
  `a46c42c852ad8f9699a6f0213c8fd78640805c33`.
- JRC36 `current_joint_receiver_constrained_height_reserve.md`, blob
  `d183fe9f8597e295607b0f0462d148fdab738808`; audit
  `6459b23422e77f45d6a93176d010bc3111619648`.
- CBF32 `root_nonstable_causal_birth_observer.md`, blob
  `5a96f340370216b76984fd1ae61193d06bb373ba`.
- HLS32 `alternative_hardcap_logarithmic_relative_derivatives.md`, blob
  `45888cc3a772c172f21c440acb256128158c01d1`.
- HLC32 `alternative_hardcap_logarithmic_hessian_and_translation_entropy.md`,
  blob `1ebd563ca1b228bb7b1c50e4796836dd92aada3a`.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
