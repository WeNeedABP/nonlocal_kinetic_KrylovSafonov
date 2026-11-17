# Root audit of actual recent Brier logarithmic conditioning

Date: 2026-11-16 UTC. Reviewer: /root.
Verdict: **NO_GAP_FOUND in BLC26 v2's stated same-prior auxiliary bound.**
The signed current hypothesis discussed in BLC22 remains OPEN.
This is a scoped written review, not formal verification.

Frozen source:
`notes/native_recent_brier_logarithmic_moment_condition.md`,
`9675387c07ba3257a62d1e6d53048a951022ab4a`.

I read the complete candidate, reopened the complete TBC source
f23d3bc7796fb18dc49b423d1a43ad40fd456cfc and complete NOC source
560e5bbde0ca2be5cb3c47d942c5b3647661ec6f, and used the NLA and IFC
interfaces already reconstructed in this window. The author supplied
the proposed mechanism before freezing; this was not a blinded review.

## 1. The recent measure and the loss prior remain exact

The seed exp(-c/h)mu_c and positive integral of actual continuations
of Pi mu_(c-u) are exactly the HVR recent population. Their weights
sum to one. It is not reinterpreted as a new physical reset process.
Conditioning on the observed first-birth record keeps its original
color masses and future row. Normalizing the one complete cohort
does not normalize away small individual fibers.

For G(v)=exp(-|v|^2)(1,v) tensor (1,v), its only nonzero eigenvalue
is exp(-|v|^2)(1+|v|^2)<=1. The squared Brier-loss weights are
indeed reversed:

    E[(I-p)^2 G | O]/[p(1-p)]=p A_0+(1-p)A_1.

No posterior on a new selected population is introduced. Fibers
with a zero color mass carry zero Brier risk and require no
definition of that unused color conditional matrix.

## 2. Uniform phase-box mass is supplied by the actual recent source

On c>=c0 choose u0<=c0/2. Each parent age c-u, u<=u0, is bounded
away from zero. IFC gives a fixed positive spatial-ball probability
for the original full process, from every retained compact initial
point after restricting the initial Student to a fixed compact.
The exact natural endpoint change of law is bounded below on its
compact-velocity event. Thus the complete actual natural parent
marginal has the asserted spatial-ball mass, proportional to its
fiber color mass.

The literal reset receiver independently puts fixed positive mass
in each of the d+1 small velocity balls. During a sufficiently short
actual original continuation, the uniform stable maximal estimate
keeps velocity in the larger ball with probability at least one
half. Its bounded velocity keeps position in the larger spatial
ball. Another exact endpoint ground factor transfers that event
to the unchanged natural continuation with a fixed lower bound.
No future-success conditioning is imposed on a source compensator.

Integrating just these positive subevents for 0<=u<=u0 in the
given recent mixture costs the factor
1-exp(-u0/h)>=1-exp(-u0)>0 for h<=1. All other ages and the seed
remain nonnegative parts of the same law. This proves the uniform
phase-box mass even as h decreases to zero. The product source
itself has the analogous bound without a continuation.

## 3. The copy estimates concern the actual tempered ballistic kernel

TBC3--4 give the scaled Levy density a uniform stable upper bound
and a lower bound by |z|^(-d-sigma)<z>^(-d-sigma). Its finite
Student channel and bounded-jump component yield TBC12,
khat_tau(z)>=c<z>^(-2(d+sigma)). TBC9 at real frequency also
makes the bounded-jump characteristic function uniformly integrable;
convolution with the independent compound-Poisson probability gives
||khat_tau||_infinity<=C. These are the two bounds used here.

Rescaling by a_tau=tau^(1+1/sigma) gives exactly

    k_tau(z)>=c a_tau^(2m-d)<z>^(-2m),
    k_tau(z)<=C a_tau^(-d),       m=d+sigma.

The compact phase boxes shift y by a uniformly bounded x+tau v,
so the lower tail remains comparable to <y>^(-2m). A stable copy
or a replacement Student observation has not been inserted.

## 4. Gram coercivity and its precise degeneracy

The vectors (1,0),(1,e_1),...,(1,e_d) span R^(d+1). Their Gram
lower bound persists uniformly for independent choices of each
velocity in its sufficiently small ball. Equivalently the sum
of the individual square infima has a fixed positive lower bound.
The balls can be chosen disjoint, and omega has a positive minimum
on their compact union.

The colored numerator of A_i is therefore at least
c m_i a_tau^(2m-d)<y>^(-2m) I, while its output density denominator
is at most C m_i a_tau^(-d). The color mass cancels, giving

    A_i>=c a_tau^(2m)<y>^(-2m) I.

The reversed-color convex combination preserves this same lower
bound for A_loss. It is explicitly a copied scale-dependent
bound, not an uncopied floor. It is consistent with ECP.

The Schur-complement calculation for the omega-weighted velocity
covariance is correct: minimizing the Gram form over its constant
coordinate gives a00 times that covariance. Since a00<=1,
its smallest eigenvalue is at least the same epsilon_tau(y).
For the logarithmic condition number, the opposite bound follows
from A_loss<=I and a00>=epsilon_tau(y), with only another factor
in log(1/epsilon_tau(y)). No unweighted second moment is assumed.

## 5. The selected-risk normalization is paid rather than discarded

NLA's whole product-start change of law has bounded endpoint
density g(V_t)/a_* times a bounded potential factor relative to
the original r receiver. The latter has p0 moments for p0<sigma.
The original stable maximal bound and X'=V therefore give the
claimed natural p0 moment from the fixed compact spatial start.
For a later reset, the same estimate conditional on its parent
position is C(1+|x_parent|^p0). Averaging the actual recent weights
introduces no factor 1/h.

The actual tempered copy has p0 moment bounded by its stable
upper comparison. Integration by parts for int r dS_r bounds it
by twice tau sup|S|, yielding its uniform moment. Consequently
both the recent output P and the literal source output R have
the displayed positive spatial moment, with all tails retained.

For r=Pp(1-p) and B=int r, the selected output probability r/B
has p0 moment at most C/B. Jensen gives

    int r log<y> <= (B/p0)log(C/B).

This is the required logarithmic selection cost. Combining it
with -log det A_loss<=C[1+log(1/tau)+log<y>] proves BLC6.
It does not give a uniform bound after dividing by B; the
log(1/B) term is genuine.

## 6. Incoming current loss and the still-unpaid ledger

For the source the predictor remains the CURRENT recent p. Its
loss density l_B=sum R_i(i-p)^2 is not replaced by the source
Bayes risk. The loss-weighted source matrix is a convex combination
of the two source color matrices, so the same pointwise lower
bound applies. Since l_B<=R_0+R_1, its moment and Jensen proof
use its OWN total loss L_B. This proves BLC21 exactly as stated.

The reciprocal-power comparison BLC23 follows by Holder with
2mq<p0 and retains both a negative power of B after normalization
and a negative power of a_tau. It cannot be called a tight clock.

The scalar NOC criterion does admit a full inequality with
integrable coefficient 1+|log tau| and B log(e/B), but BLC has
not supplied such a full inequality. In particular
(B-L_B)/h-D_I is unchanged. Neither the two separate logarithmic
bounds nor their bounded determinants give a sign to that source.
The proposed log-determinant corrector must still keep its full
matrix, posterior and source derivatives. The audit certifies
the conditioning bounds, not that missing signed pairing or
the unrestricted mathematical target.
