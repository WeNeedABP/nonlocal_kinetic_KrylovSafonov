# Double even-source reservation and linear classical spatial fidelity

Date: 2026-11-10 UTC. Author: /root.
Abbreviation: **DLF**.
Status: new auxiliary derivation; independent audit requested.

The input is the actual native clipped classical field, not just an
ordinary posterior bound. One finite even channel is removed by a bounded
killing likelihood. A second copy remains available. A subsequent fast
ground-state change cancels the incoming source weight in a linear
receiving-deficit estimate. This yields linear L1 spatial fidelity on
one specified new law, while retaining a genuine constant reset.

## 1. Exact input and channel

Write sigma=2s in (0,2), m=d+sigma, and nu(dw)=|w|^(-m)dw.
Fix a finite horizon H with the original strict future buffer. Retain
the observed birth coordinate s, immutable tag I, and one common
conservative Hunt family with original even row

    lambda <= q(t,x,v,w)=q(t,x,v,-w) <= Lambda.

At age zero the tagged cohort has mass at most one and product receiver
r0(v), independent of s,x,I. Its spatial birth measures are retained.
The same deterministic field f(t,x,v) takes values in [0,1]. With the
true exit tau and actual overshoot retained, assume

    F_c = f(s+c cap tau, Z_(s+c cap tau)),
    dF = dM + dB,
    E |F_0-I| + E TV(B;[0,H]) <= D,                 (DLF1)

where M is a true martingale on this bounded horizon and B is continuous
predictable finite variation. Let e=P(tau<=s+H). CPB supplies such a
stopped clipped field with D=O(alpha)+o_j(1) on a fixed strip.
The notation in DLF1 abbreviates stopping at the actual physical exit;
it does not replace an overshoot by a boundary value.

For an actual first product-source cohort, DLF1 is to be checked by the
same one-source optional sampling: its first source occurs at most once,
the subsequent age integral is a subintegral of the original work, and
the bounded stopped near-bit deficit is tested at the true source time.
This lemma does not infer DLF1 from a small posterior risk alone.

Let r(v)=c_m <v>^(-m), and fix

    h(v)=epsilon*c_m <v>^(-M),     M>d+sigma.

Choose epsilon structurally small enough that the even finite channel

    K(v,dy) = h(v)/2 * [r(y)+r(2v-y)] dy             (DLF2)

satisfies 2K(v,d(v+w)) <= (lambda/2)nu(dw). Its total rate is h(v).
This follows from the natural Student product/reflected bound used in
ERN and h<=epsilon*r. Thus both copies are genuine subchannels, and
removing one leaves an even row at least lambda/2 with a second K
still dominated by the remaining kernel. All tails are included.

## 2. Remove one channel on the actual path space

Mark one copy of K, and let N_K be its event count. The bounded
state-dependent rate h(V_c) gives the mean-one removal likelihood

    L_H = exp(integral_0^H h(V_c)dc) 1_{N_K(H)=0}
          <= exp(H ||h||_infinity).                 (DLF3)

It preserves the initial tagged law. Under the new law P^- the common
generator has row q^-=q-K/nu. It is still increment-even and uniformly
stable-comparable. The no-mark construction is a finite-channel
likelihood, not a change of the infinite small-jump reference.

Under P^-, the stopped field satisfies

    dF = dM^- + dB
          - 1_{c<tau-s} integral K(V_c,dy)
                [f(s+c,X_c,y)-f(s+c,X_c,V_c)] dc.    (DLF4)

The old B is the same path functional and has expectation at most
exp(H||h||)D under P^-. Formula DLF4 uses the true receiving value
when a prospective jump exits. After the true exit F is constant.
Boundedness and integrable finite variation make the localized
martingale in DLF4 a true martingale.

Define G=|F-I|=I+(1-2I)F. Before exit, let

    G_y(c)=|f(s+c,X_c,y)-I|,   k_c=h(V_c).

The binary identity turns the removed drift exactly into

    dG = dN + (1-2I)dB
                  + k_c G_c dc - integral K(V_c,dy) G_y(c)dc.

Use k_c=0 after exit. Multiplication by exp(-integral_0^c k_a da),
optional expectation and the nonnegative terminal deficit give

    E^- integral_0^(H cap (tau-s))
            integral K(V_c,dy) G_y(c) dc <= C_H D.   (DLF5)

The same discounted identity stopped at any bounded age S<=H gives
E^-|F_S-I|<=C_H D. Consequently

    E^- TV(B^-;[0,H]) <= C_H D,                     (DLF6)

because the variation of the new finite-channel drift is bounded by
the sum of its receiving deficit and ||h|| times the live deficit.
The same actual true-exit event has probability at most C_H e.

There is no square-root conversion in DLF5. It is a linear absolute
receiving-deficit estimate for the specified removed-channel law.

## 3. Ground-state transform of the removed law

Apply FGT to q^- with weight h, and reweight the initial receiver to
r0^h=r0 h/a0, where a0=integral r0 h>0. Write

    V^-potential = L_(q^-)h / h >= -C_M,
    a_* = integral r h,       r_h = r h/a_*.

The full tagged path density of the resulting law P^{-,h}, relative
to P^-, through any bounded stopping age S is exactly

    Z_S = h(V_S)/a0 *
           exp(-integral_0^S V^-potential(s+c,Z_c)dc). (DLF7)

It is bounded above on the fixed horizon. All FGT moment, own-posterior
and full-bracket conclusions apply with the remaining even row q^-,
provided their stated exponent choices are made. The original field
and true exit remain the same path observables.

The product half of the second reserved K has transformed density

    [h(v)r(y)/2] h(y)/h(v) = (a_*/2) r_h(y).          (DLF8)

Thus this very law retains a genuine constant-rate reset with fixed
receiver r_h. No removed channel is counted a second time. The reflected
half and all other physical jumps remain in the full continuation.

## 4. The incoming weight cancels, giving linear spatial fidelity

Define the deterministic spatial field

    m_f(t,x)=integral r_h(y) f(t,x,y)dy.               (DLF9)

For binary I, absolute averaging is exact:

    |m_f(t,x)-I|=integral r_h(y)|f(t,x,y)-I|dy.

Since r_h<=||h|| r/a_*, the product half of DLF2 gives, pointwise at
the incoming state,

    h(v)|m_f(t,x)-I|
       <= (2||h||/a_*) integral K(v,dy)|f(t,x,y)-I|.  (DLF10)

At each age in DLF7, retain h(V_c) instead of replacing it by its
supremum. The lower potential bound and DLF10 then imply

    E^{-,h} integral_0^(H cap (tau-s))
            |m_f(s+c,X_c)-I| dc <= C_H D.

After exit the integrand is at most one. DLF3 and DLF7 bound the
probability of that same event by C_H e. Therefore

    boxed:
    E^{-,h} integral_0^H |m_f(s+c,X_c)-I| dc
                                      <= C_H (D+e). (DLF11)

The bound is linear L1. SBB's receiving-square argument on its original
GSR law gave a linear squared deficit, hence only a square-root L1
bound by that argument. DLF11 changes the actual law in the explicitly
specified order; it is not an improvement asserted on SBB's unchanged
law without this removal.

The ordinary spatial Bayes risk on P^{-,h} is also at most C_H(D+e)
after age integration. This follows either by testing with m_f and
|m_f-I|^2<=|m_f-I|, or from FGT. The added content is that the particular
classical spatial field itself has the linear absolute error.

## 5. Conditional consequence for the logarithmic noisy trace

Suppose, in addition to DLF1--11, that the spatial field used for the
classifier obeys

    |m_f(t,x)-m_f(t,y)|
       <= exp(C1 alpha) |x-y|^(alpha/(1+sigma)),      (DLF12)
    E^{-,h} integral_0^H |m_f(s+c,X_c)-I|dc
       <= C alpha.

The normalized sharp-field setting supplies such a spatial modulus
after its prescribed fixed-alpha classical limit; a fixed-j smooth
field is not silently assigned a uniform Holder norm. Any approximation
and true-tail errors must be removed in that native order first.

Observe age c and birth s exactly, choose c uniformly on a fixed
positive-length interval, and add independent spatial Gaussian rG.
For 0<epsilon<=1/8, the closed level sets {m_f<=epsilon} and
{m_f>=1-epsilon} have separation at least

    exp[-(1+sigma)C1-4(1+sigma)epsilon/alpha].

The nearest-level-set classifier therefore has error at most
C alpha/epsilon plus the Gaussian probability of exceeding one third
of this separation. Set r=exp(-z) and
epsilon=alpha*z/[16(1+sigma)]. For z>=z0 and alpha*z<=1+sigma,
the binary observation risk obeys

    boxed: R_alpha(exp(-z)) <= C/z.                 (DLF13)

The Gaussian tail is at most C exp(-3z/4) using its first absolute
moment and is absorbed. There is no velocity cutoff and no tail-power
loss in the exponent of z. In contrast, LSP's original unweighted
cutoff argument gives z^(-theta), theta=beta/(d+sigma+beta)<1.

DLF13 is a conditional classifier consequence on this one specified
transformed family. It does not commute a later high-reset limit with
zero observation noise. The estimate 1/log(1/r) remains too weak to
justify that interchange through a rapidly growing likelihood.

## 6. Source map, obligations and next test

- CPB: research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md,
  blob 9c264371414cff9e6206dfe9c9abb6c36147c00d, for the actual stopped
  classical field and its native continuous-variation budget.
- ERN: research/2026-11-09-signed-current/notes/even_refreshed_risk_native_faces_and_transport_ledger.md,
  blob 925e0cfa0a573dad110e80a968e440b4c627c9c2, for the even
  product/reflected channel. Its domination is rechecked in DLF2.
- FGT: fast_student_ground_state_native_transfer_and_jump_moments.md,
  blob fae39520f1f63fe17a4e092914784ccfa9e8b9be, and its exact
  root audit e90ec477b6f2886374e38c06f4bc840e093b1900.
- LSP: research/legacy-root/notes/2026-10-27a/limiting_spatial_label_partition_20261027a.md,
  blob fc5d60fc9df3e06617f88ccbd0804a31ef7549d0.
  Sections 2--3 were read and the finite-channel deficit/classifier
  mechanism was reconstructed here with the incoming h cancellation.
  This note does not newly audit LSP's entire sharp-failure realization.

The next test is an independent audit of the stopped removal identity,
the second source reservation, and the weight cancellation. Any use of
DLF13 must check DLF12 on the exact native limit. No spatial minorant,
integrable full-current bound, or target resolution is claimed.
