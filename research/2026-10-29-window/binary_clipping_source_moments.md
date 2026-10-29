# Original clipping sources have a linear L2 variation budget

Date: 2026-10-29. Author: /root/binary_current.
Status: elementary auxiliary estimate and original Campbell extension;
independent audit requested. No new-law source transfer is asserted.

Exact sources read in full:

- MRP, ../../sharp_profile_relaxed_martingale_realization_20261027a.md,
  24bf43568433987c8b6f000bae1ca60d227d8b25, especially MRP5--7;
- CDR, binary_campbell_full_diagonal_response.md,
  94b0d36f480c71506206e5d534f35a74001ec35c;
- EBD, coupling_exponential_bracket_diagonal_response.md,
  de2d30dfb8d0cb24d6e3c2110d5c013fa37af877;
- CAR, binary_campbell_age_rectangle.md,
  9da361ce0edc205eed5a4e49bb0c1246426fb187;
- ORT, binary_original_receiver_count_trace.md,
  6f4bb53e0c99b94fac3487e471218befbbbdd5ee.

## CSM1. A nonnegative submartingale's continuous compensator

Let X>=0 be a submartingale of class D with decomposition

    X=X0+L+A,

where A0=0 and A is continuous predictable increasing. Suppose p>1
and X_T is in Lp. Then

    ||A_T||_p <= p ||X_T||_p.                         (CSM1.1)

Here is a proof at the level needed below. Stop first before A exceeds
an integer, and localize the martingale. Integration by parts gives

    X_t A_t^(p-1)
       =int_0^t A_s^(p-1)dX_s
          +int_0^t X_s d(A_s^(p-1)).

The last term is nonnegative, and A is continuous, so there is no
quadratic-covariation or jump correction. Replace A by A+epsilon in
this calculation if p<2, then let epsilon decrease to zero. Taking
expectations and using the martingale part's zero mean gives

    E A_t^p/p <= E[X_t A_t^(p-1)].

Holder's inequality implies ||A_t||_p<=p||X_t||_p. For stopping times
in the localization, the positive submartingale inequality and Jensen
give ||X_tau||_p<=||X_T||_p. Alternatively first stop X as well and
remove that localization by its class-D/Lp bounds. Fatou removes the
A localization and proves CSM1.1. This is a standard compensator
estimate; the new application here is to the saved sharp source.

## CSM2. Apply it to the exact original overshoot compensators

Let M=U_alpha(t,Z_t) be the ORIGINAL true martingale of MRP. Its
clipping F=clip_[0,1]M has source

    B^F=A^- -A^+,

where A^- and A^+ are the continuous predictable compensators of
M^- and (M-1)^+. MRP6 pays their continuity, including jump
corrections and possible continuous-martingale local time.

Both convex functions are nonnegative submartingales. By CSM1,

    ||TV(B^F)||_p
       <=p[||M_T^-||_p+||(M_T-1)^+||_p]
       <=2p ||dist(M_T,[0,1])||_p.                   (CSM2.1)

MRP5 already gives the right side O(alpha) at p=2. Thus, with no
additional hypothesis,

    ||TV(B^F;[0,T])||_2<=C alpha.                     (CSM2.2)

More generally, each fixed finite p has the same O_p(alpha) bound
after reducing the admitted alpha range so that its original spare
phase moment pays the p-th power of the logarithmic growth envelope.
This last observation is not a uniform-in-p exponential assertion.

For every original-law random weight W in L2,

    E[|W| TV(B^F)]<=C alpha ||W||_2.                  (CSM2.3)

In particular an UNCAPPED count of a fixed bounded-rate receiving
channel is permitted. A maximum of a compensated readout martingale
is also permitted whenever its original L2 norm has been established.
The weight can be correlated with the field, source, and original
coefficient. No independence is used.

## CSM3. Uncapped original Campbell source variation

Use CAR's finite receiving channel of rate at most q, fixed independently
of alpha, and record EVERY selected birth before S0<T. Let N_T be its
full count and let Q_C be its finite Campbell measure of future records.
Its total mass m=E N_(S0)<=qS0 is fixed. Each source contribution on one
original path is counted at most N_T times. Therefore

    int TV(B^F after birth) dQ_C
       <=E[N_T TV(B^F)]<=C_q alpha,                  (CSM3.1)

since ||N_T||_2 is bounded by the fixed-rate exponential count bound.
Thus the clipped SOURCE variation has no count-entropy loss. This
does not remove the distinct count factor in the near-bit deficit
or full color-energy bounds of CAR2.

For CAR's fresh product births one can also see this conditionally:
its normalized future laws are original martingale laws with uniform
phase moments. The terminal overshoot is O(alpha) in L2 under each
such law, so CSM2 applies there directly, without requiring their
possibly nonuniform initial tagged deficits to be small.

## CSM4. Full diagonal response for all finite-rate births

The EBD/CDR readout bracket estimate is independent of the prior.
It therefore holds after disintegration of the UNCAPPED Campbell
measure in its observed birth time, without disclosing an event in
the future of that birth. The copy marking and martingale product
are the same as CDR; only the aggregate terminal weighting changes.

Put L_alpha=log(e/alpha) and

    ell_alpha=1+L_alpha/log(e+L_alpha).

The fixed-rate count bound and 0<=chi_T=|F_T-I|<=1 give ORT's estimate

    int chi_T dQ_C=E[N_(S0)chi_T]<=C_q alpha ell_alpha. (CSM4.1)

For completeness, if d=E chi_T, entropy against the count exponential
moment gives

    E[chi_T N_T]
       <=d[log(1/d)+qT(exp(theta)-1)]/theta.

Choose theta comparable to log(e+log(1/d)/(1+qT)); monotonicity of
d times the resulting logarithmic factor gives CSM4.1. This is the
existing count mechanism, not a new improvement to its sharp order.

The terminal overshoot obeys

    int dist(M_T,[0,1])^2 dQ_C
       <=||N_T||_2 ||dist(M_T,[0,1])||_4^2<=C_q alpha^2. (CSM4.2)

The fixed fourth moment follows from the same MRP growth/maximal
moment envelope after taking alpha sufficiently small. It is not
inferred from an L2 bound alone. Likewise, the recorded receiving
deficit is O(alpha ell_alpha): use the original optional-sampling
count identity and pay receiver overshoots by
||N_T||_2 ||sup_t dist(M_t,[0,1])||_2. This also follows from ORT.

Normalize Q_C only inside the finite-measure entropy pairing of CDR3.
Its exponential readout-transform moment is at most C m, uniformly
in alpha. Substituting CSM4.1 instead of O(n alpha), and CSM4.2 for
the overshoot, gives the entire all-mark source-age diagonal response

    Cross_Campbell <=C_q sqrt(alpha) ell_alpha L_alpha
       <=C_q sqrt(alpha)[1+L_alpha^2/log(e+L_alpha)].   (CSM4.3)

This still tends to zero. The posterior is the LIVE posterior under
the actual birth-time-disintegrated Campbell law. It is not replaced
by an unconditioned posterior or by the posterior of an individual
recording index. The finite Campbell probability normalization is
legitimate because its post-birth martingale identities were proved
by optional sampling and summation in CAR1.

With the O(alpha) source payment CSM3.1 and the O(alpha ell_alpha)
initial/terminal replacements, the corresponding CDR4 signed-current
identity holds for ALL births, with error bounded by the right side
of CSM4.3. The earlier capped first-source version has the better
O(sqrt(alpha) L_alpha) rate and already suffices to force its positive
interior-current budget; no priority is changed.

## CSM5. Exact limitation for changes of law

CSM2.3 can weight the ORIGINAL source process under a specified density
with a paid L2 norm. It does not identify that process with the complete
clipping source after changing the jump compensator. The additional
drift from the changed receiving operator must still be paid. In
particular BRS's alpha log q lower cost for prescribed bounded-reservoir
mixing resets is not removed by this original-source L2 estimate.

The remaining original coefficient-revelation current contains a
conditional coefficient covariance, not a field jump increment. None
of CSM1--4 bounds it by the source variation or by the already paid
live cross. The unrestricted Holder target remains unresolved.
