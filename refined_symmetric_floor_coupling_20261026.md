# A symmetric two-channel coupling of the common stable floor

Date: 2026-10-26. Current comparison proposed by `/root`; reconstruction
and provenance reconciliation by `/root/quantitative_coupling`, with
`/root/reset_translation` identifying the existing sharper KP6 input.
Status: exact verification of existing coupling algebra and its present
VCB interface, self-checked; separate audit pending.

This improves the allocation relative to VCB's two independent full
floors, but is NOT a newly discovered coupling family. The maximal
two-channel construction is already KP6, and the finite cyclic extension
is already KP13, in `coupling_probe.md`, frozen
`db4951cee5f2ffa7472a29b1d9e44834702d4ba1`. Those sections and the parked
numerical scope KP14 were checked during this reconstruction. VCB was
read in full, frozen `696f29855ce355822144db395fcabe466c2f6e41`.
The note records exact compensation and finite-annulus realization for
the current comparison; it does not supply a global projective barrier.

## RFC1. Marginal kernels and the two finite channels

At an admitted scalar source pair let

    K_i(w)=lambda nu(w)+R_i(w),
    nu(w)=|w|^(-1-sigma),
    0<=R_i(w)<= (Lambda-lambda)nu(w),
    R_i(w)=R_i(-w).

The original source kernels can depend arbitrarily measurably on their
source states. Set W=V0-V1. Choose any nonzero predictable D and a finite
nonnegative density q_D satisfying

    q_D(w)<=lambda min{nu(w),nu(w+D)}.

Use the following two joint channels, each with density q_D(w)/2:

    channel minus: (Delta V0,Delta V1)=(w,w+D),
    channel plus:  (Delta V0,Delta V1)=(w+D,w).

They change W to W-D and W+D respectively. Each coordinate receives
the SAME marginal increment density

    g_D(u)=[q_D(u)+q_D(u-D)]/2<=lambda nu(u).            (RFC1.1)

The inequality uses q_D(u)<=lambda nu(u) and
q_D(u-D)<=lambda nu((u-D)+D). Couple the remaining floor density
lambda nu-g_D synchronously, by increments (u,u), and use independent
single-coordinate channels for R_0 and R_1. Each complete marginal
kernel is therefore exactly K_i. No joint symmetry is required of the
chosen q_D, and no new coefficient regularity is introduced.

## RFC2. Exact relative generator and compensation

Let B(Y,W) be any admitted test, with Y=X0-X1 and Y'=-W. Synchronous
floor jumps leave B unchanged. Adding the two half-rate channels gives
the exact relative generator

    A_RFC B
      =-W partial_Y B + L_(R0,R1) B
         +(bar_q_D/2)[B(Y,W-D)+B(Y,W+D)-2B(Y,W)],       (RFC2.1)

where bar_q_D=integral q_D(w)dw and L_(R0,R1) is the independent
relative generator of the two excess kernels only.

This formula preserves all original truncation drifts. In the usual
coordinate truncations, the linear compensation in the minus channel
is proportional to
w 1_(|w|<=1)-(w+D)1_(|w+D|<=1). The plus channel has its exact negative
at the SAME mark w and same rate, so they cancel. Synchronous jumps
have zero relative linear compensation. The two full excess kernels
are even, so their marginal annular compensation drifts vanish. One
must not instead assign separate zero marginal drifts to arbitrary
finite nonsymmetric pieces.

In particular, with delta_w^2 B=B(Y,W+w)+B(Y,W-w)-2B(Y,W),

    L_(R0,R1) B
         <=(Lambda-lambda) integral [delta_w^2 B]_+ nu(w)dw. (RFC2.2)

Thus the independent positive-part cost is charged to Lambda-lambda,
while the entire common floor is used either synchronously or through
the controlled symmetric relative jumps. This is an exact improvement
over retaining two independent full stable floors. The sharper EXISTING
KP6 allocation also synchronizes min(R0,R1), leaving only the unmatched
kernels K_i-min(K0,K1). Its exact excess generator is

    (1/2) integral delta_w^2 B |K0(w)-K1(w)|dw,

and its positive-part upper bound has coefficient (Lambda-lambda)/2.
The remaining common density min(K0,K1)-g_D is nonnegative. In SCI the
additional common residual min(R0,R1) is a finite proposal, so the same
annulus realization below applies. The weaker allocation in RFC2.1 is
valid, but should not replace this available sharper option in a profile
search. The two formulas are separate allocations, not inconsistent
claims about one fixed joint generator.

## RFC3. Maximal overlap rate and finite-annulus realization

For the maximal choice q_D(w)=lambda min{nu(w),nu(w+D)}, direct scaling
and splitting at w=-D/2 give

    bar_q_D=lambda c_sigma |D|^(-sigma),
    c_sigma=2^(sigma+1)/sigma.                         (RFC3.1)

Indeed for D=1 the larger of |w| and |w+1| is |w+1| on [-1/2,infinity),
whose negative (1+sigma) power integrates to 2^sigma/sigma; reflection
gives the other half. Multiplying this q by any factor in [0,1] is also
admissible and scales only the symmetric relative-jump term.

The construction is finite away from D=0. More explicitly, stop while
0<d<=|D|<=R<infinity. Since at least one of |w| and |w+D| is at least
d/2, q_D(w)<=C_d:=lambda(d/2)^(-1-sigma). Hence the fixed even integrable
density

    p(w)=min{lambda nu(w),C_d}

dominates g_D as well as q_D. Use the synchronous additive Levy measure
lambda nu-p, a nonnegative even measure, then finite synchronous
proposals p-g_D and the two finite half-rate capture proposals. Add the
original finite SCI excess proposals. This is a nonexplosive interlacing
construction with exact original SCI marginal generators.

The additive measure lambda nu-p is an explicit finite removal from
the stable measure, rather than a new raw measurable-process existence
assertion. It retains nondegenerate small jumps. Its characteristic
exponent differs from the stable exponent by a bounded function, so
the usual positive-time Fourier-integrability density property is
retained as well. If desired, taking q only a fixed fraction below one
allows a reserve below the same fraction of the stable floor.

No passage through D=0, globally infinite-rate capture construction, or
limit through arbitrarily small scales is supplied here. Those require
separate arguments or a channel cutoff near D=0.

## RFC4. Relation to the proved cone barrier

For VCB's F(Y,W)=(|W|^(2m)+Y^2)^(alpha/2), m=1+sigma,
beta=m alpha, set D=W!=0. The RFC term uses F(Y,0) and F(Y,2W).
Writing rho=|W| and |z|=|Y|/rho^m<=epsilon<=1, its bracket divided
by rho^beta is bounded by

    epsilon^alpha+(2^(2m)+epsilon^2)^(alpha/2)-2
       <=epsilon^alpha-1+C_sigma alpha,              (RFC4.1)

uniformly for beta<=min(1,sigma)/2. The coefficient of epsilon^alpha
again remains exactly one. The independent positive-part estimate in
VCB2 now has coefficient C_sigma(Lambda-lambda), by RFC2.2, and the
transport bound is unchanged. Choosing epsilon=exp(-L), alpha L<=1,
and L sufficiently large therefore gives another strict cone barrier
by exactly VCB4's absorption argument. The additional C_sigma alpha
in RFC4.1 is a paid capture-channel constant, not an independent full-
floor cost.

For a general projective target W_target, choosing D=W-W_target sends
one half of capture events to W_target and the other half to
2W-W_target. That second destination is essential to the symmetric
floor construction and cannot be discarded in a profile test. It is
different from VCB's one-direction channel with independent leftover
floor noise. No profile controlling all angular regimes, and no target
Holder conclusion, is proved by RFC1--4 alone.

## RFC5. Recovered disjoint cyclic extension (KP13)

The proposed N-cycle permutation is also already present in KP13. For
an integer N>=2, D>0 and t in [-D/2,D/2), define increments

    w_j=t+(j-(N-1)/2)D,  j=0,...,N-1,
    q(t)=lambda(|t|+(N-1)D/2)^(-1-sigma).

Use the N channels (w_j,w_(j+1)), with cyclic last index, each at
density q(t)dt. Their N increment bins are disjoint up to endpoints.
Each marginal removes the same density, pointwise at most lambda nu;
there is no 1/N reservation loss. Coordinate truncation compensations
telescope exactly around the cycle. The relative increments are -D in
N-1 channels and +(N-1)D in the final channel. Thus its generator is

    r_(N,D){(N-1)[B(Y,W-D)-B(Y,W)]
                       +B(Y,W+(N-1)D)-B(Y,W)},

    r_(N,D)=(lambda 2^(1+sigma)/sigma)D^(-sigma)
                        [(N-1)^(-sigma)-N^(-sigma)].

The rate follows by direct integration of q on its base interval.
Negative D reverses the orientation. The full finite relative-jump
first moment is zero; if one uses a separate relative unit truncation,
its corresponding finite drift adjustment must still be included.
The raw finite-channel generator above is unambiguous. The unused
common intensity can be synchronized, and min(R0,R1) can again be
synchronized to retain the sharper unmatched-difference coefficient.

More generally a base interval of width less than |D| has disjoint
shifts and permits the same minimum-density construction on those bins.
This is a restriction of the already available cycle family, not an
increase in its full-rate control. The desired -D jump frequency tends
to one as N increases, but its total rate is O(lambda |D|^(-sigma)N^(-sigma));
the compensation does not become rare at a fixed desired reset rate.

KP14 already tested enlarged cycle and other coupling policy families
without finding a general-contrast global sign, and parked those broad
sweeps. Those are finite numerical failures, not a proof that all costs
or policies fail. A new global search needs a specific additional reason
beyond rediscovering these controls. The new VCB cone inequality is
preserved separately; RFC does not turn the earlier parked global
problem into a proved result.
