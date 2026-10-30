# Independent audit: conditioning the non-birth clock

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Source: `clock_reduced_nonbirth_clock_entropy.md`, frozen Git blob
`a276284c7743b09a5f5513ab4143300db90e35be`.
The original audit reconstructed predecessor blob
`65b66288b37f6b8c816bc1339ff4d5e50a5f5d23`; NACA8 below checks the
exact all-strip quantitative strengthening in the current frozen source.
Status: **NO GAP FOUND in NAC1--17 and their stated scope.**
SLC2--4's complete Poisson independence and Palm derivation were reread
for this audit. The reduced-clock process retains its finite A jumps.

## NACA1. Initial enlargement and endpoint kernels

SLC proves that the common q clock is Poisson relative to the enlarged
original progressive history, including strong future-increment
independence. Independent A/non-A marking gives a joint Poisson random
measure with independent channel projections. For each deterministic
s, future A increments are independent jointly of F_s and future N_0;
past N_0 is already in F_s. Factorization of the joint Laplace
functional and a monotone-class argument prove that revealing complete
N_0 leaves the A compensator dt nu_A(dq) unchanged. The stopping-time
version follows by the same finite-band approximation used in SLC.

SLC's full-clock Palm transition identity retains the actual strict
history and actual endpoint kernel. Conditioning on fewer future
clock data is a tower operation and preserves that kernel, both at a
known non-A atom and under the actual A Palm compensator. No arbitrary
future endpoint conditioning is inserted. The statements hold for
almost every admitted conditioned clock and its actual Palm measures,
with the same null-set coverage used in SLC/SDR.

Consequently accepted A weights have predictable rate a_s<=lambda_A/2
in the enlarged filtration. This is a deterministic conditional bound;
it differs essentially from the random finite-count envelope obtained
by revealing the complete A clock as well.

## NACA2. The range jumps are present in the reduced clock

Removing a finite band-channel leaves an infinite-activity, driftless,
strictly increasing non-A subordinator S_0. Its continuous inverse
has d tau_0 supported on the closed clock range. Fill only its jumps.
Independent finite A times almost surely do not coincide with non-A
atom times, so their operational images lie on that range. Stieltjes
change of variables gives their compensator

    d tau_0(u) nu_A(dq) P_(tau_0(u),q)(dw).

Their q band is fixed and Q/q is structurally comparable, so their
endpoint second moments are uniformly finite. The velocity has both
the non-A continuous martingale part and these finite genuine jumps.

The position identity dXhat=M d tau_0 remains exact. Since tau_0 is
continuous and of finite variation, the product rule yields

    d(Xhat-tau_0 M)=-tau_0 dM

with no extra jump product. The predictable bracket includes both the
du covariance and the A covariance on d tau_0. The source correctly
retains the latter rather than reusing a fully continuous equation.

## NACA3. Conditional future remainder and its bridge endpoints

The unchanged accepted-birth compensator gives the exact conditional
Duhamel remainder

    R_s^t=E[(1/h)integral_s^t e^(-(t-r)/h)a_r dr|H_s].

Its drift is -e^(-(t-s)/h)a_s ds/h and its terminal value is zero.
On the last epsilon physical time units it lies in [0,K], where
K=a_max epsilon/h. Both R and the accumulated drift are bounded on
this interval, so the martingale part is square integrable. FEB applies
conditional on N_0 and bounds its full entropy bracket by K.

At a non-A time known under the conditioning, the time is predictable.
The remainder's finite-variation drift is continuous, hence its
martingale jump has conditional mean zero. Thus

    E[R_after|H_pre]=R_pre.

This is the exact source-free left-mean identity needed to insert an
endpoint-posterior bridge. The actual bounded-tilt endpoint law is
unchanged by NACA1. FEB/EWB bound its additional energy by twice the
physical jump Bregman; optional extra endpoint revelations consume
nonnegative omitted entropy. Monotone summation proves NAC7 over all
non-A intervals in the strip. Its global equation still has the
negative drift and finite A jumps on the clock range.

The old terminal weight has posterior
2-exp(-lambda_A(t-s)/2)W_s, because future A counts remain Poisson.
Its posterior is constant through a non-A bridge. The recent terminal
weight there is the fixed background c=e^(-(t-s)/h)Z_h(s-) plus the
R posterior. Its added current is exactly J_R, and its density dominates
the R-weighted density. Thus the same energy pays the full relative
extra current; common observation preserves it by the perspective.

## NACA4. WIC variation is locally paid by the same entropy

For x,y,c>=0, joint convexity and homogeneity of the logarithmic
Bregman, equivalently log-sum, imply

    D_Phi(c+y,c+x)<=D_Phi(y,x).

At a non-A jump the recent background c is unchanged. Since R has
conditional mean R_pre, the recent endpoint entropy increase equals
the expected Bregman from c+R_pre, and is bounded by the R jump
Bregman. Therefore sum I_1<=K. WIC's I_u/u and additional-half-current
terms cost only structural multiples of this one sum. The resulting
O(epsilon/h) bound is independent of the positive observation width.
Neither the anti-heat Fisher sign nor the genuine entropy edges change.

## NACA5. The finite A operator uses the post-jump weights

For a terminal-weighted state measure, the product formula gives the
A contribution E[B_after(phi_after-phi_pre)]. Replacing B_after by
B_pre would omit its jump cross term. At A events the actual recent
weight splits as

    B_after=eta Z_h(s-)+R_after+eta b_s/h
           =B_circ+eta b_s/h.

The explicit last term is eta(S_tr-S_in)/h and must be retained for
TSC's incoming/receiving source conversion. Likewise the whole weight
at the event is G_after=2-gamma W_pre/2, while
G_pre=2-gamma W_pre. These obey G_pre<=G_after<=2G_pre.

The remaining nonbirth operator is exactly the difference between
post- and pre-state observations with the SAME post weights B_circ,
G_after. Both observations use the same positive covariance at that
physical time because it depends only on N_0. Thus the pre/out/in
construction uses one actual normalized A-event Palm measure throughout.

## NACA6. Perspective production and its uniform bound

For H(m,n)=integral n log(n/m), convexity gives the exact difference
identity

    DH_current[in-out]=H(in)-H(out)
                        -D_H(in;current)+D_H(out;current).

Dropping the negative first Bregman proves NAC13. Direct expansion
of the second, together with m<=m_out<=2m, gives

    D_H(out;current)
      =D_Phi(n_out,n)+n_out log(m/m_out)+(m_out/m-1)n
      <=D_Phi(n_out,n)+n.

Both the sign of the logarithm and the factor-two bound are correct.
The common PRE-state observation is a positive mass-preserving kernel.
Unnormalized log-sum therefore proves

    integral D_Phi(n_out,n)
       <=E_A D_Phi(B_circ,B_pre)
       <=E_A D_Phi(R_after,R_pre).

No equality between the conditional post and pre R means at an A
jump is required here. Adding the same nonnegative background suffices.
The observation step is joint convexity for the unnormalized scalar
Bregman, so it does not introduce a rare-event normalization factor.

On the conditional A Palm measure the prehistory law is unweighted:
the A rate is constant after N_0 conditioning. The unchanged birth-rate
bound and Duhamel formula give E[Z_h(s)|N_0]<=a_max. Since R_after<=K
and G_after<=2, all relevant nonbirth masses are bounded uniformly
when epsilon<=h<=1. The cap n_in<=(1/h+K)m_in yields
H(in)<=mass(n_in)log_+(1/h+K), while H(out)>=-mass(m_out)/e.
These facts prove the C lambda_A[1+log(1/h)] term in NAC16.

The remaining positive Bregman integrates, by the actual A compensator,
to the expected sum of A jump entropies. They are part of FEB's same
nonnegative total entropy bracket and cost at most K. Thus

    integral_(t-epsilon)^t P_A,circ(s,t)ds
       <=C epsilon[1+log(1/h)]+a_max epsilon/h.

Positive entropy regularization and monotone Bregman limits justify
zero recent densities; no lower bound for them is used. Every step is
uniform in a common strictly positive observation width.

## NACA7. Remaining gate

NAC genuinely transfers the localized future-birth entropy budget to
the reduced clock, pays its non-A terminal-weight variation, and bounds
the finite A nonbirth entropy production without spatial derivatives.
The finite A state jumps and explicit birth cross source remain.
TSC converts that source only in the stated ordered fixed-observation
diagonal limit.

The incoming-history term and true terminal spatial entropy edge in
WIC/BCI still survive. Removing a finite A channel does not improve the
small-q critical clock asymptotics. No full signed current estimate,
free Fisher budget, or original-target resolution is implied.

## NACA8. Exact cap and all-strip strengthening

The revised source removes the restriction epsilon<=h by retaining the
exact Duhamel cap

    K=a_max(1-exp(-epsilon/h))<=a_max min(epsilon/h,1),
    0<epsilon<=t, 0<h<=1.

All preceding positive-supermartingale and endpoint comparison steps
use only this amplitude K, so their bounds become exactly K or 2K.
The conditional masses in the finite A estimate remain structurally
bounded because K<=a_max; they never require epsilon/h<=1 separately.
The finite A nonbirth bound is therefore

    C epsilon[1+log(1/h)]+K.

The added explicit same-Palm explanation for E_A Z_h(s-)<=a_max is
correct: after conditioning on N_0, A has constant rate and its Palm
prehistory is the ordinary prehistory, while accepted births still
have predictable rate at most a_max. Thus the exact-cap strengthening
has no new filtration or source premise. NO GAP FOUND at the revised
source hash recorded above.
