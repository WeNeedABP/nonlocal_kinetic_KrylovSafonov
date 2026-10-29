# Independent audit of the curvature budget and original receiver-count trace

Date: 2026-10-29. Auditor: `/root`.

Frozen sources read in full:

- `binary_curvature_budget_and_fresh_receiver.md`, Git blob
  `5dd3b3572b229db29b7b87e036d95964a0d24507` (CBR1--5).
- `binary_original_receiver_count_trace.md`, Git blob
  `6f4bb53e0c99b94fac3487e471218befbbbdd5ee` (ORT1--5).

Verdict: **NO_GAP_FOUND in the stated auxiliary results**, using the
explicit MRP, SFC, SAC and OCC interfaces at their recorded versions.
Neither note proves the missing mixed-current upper bound or the exact
target. This audit reconstructs the new calculations; it does not
independently reprove every inherited interface.

## 1. Paired current and fresh source

With v=b(1-b), S=b_++b_--2b and Aodd=b_+-b_-, averaging the two
signed one-jump currents gives exactly

    j=v delta-k S-a(S^2+Aodd^2)/4.

Completing the S square gives CBR1.2 with the coefficient
v^2(delta-k)^2/a. Both proposed upper bounds for j_+ are nonnegative
and valid simultaneously. Their minimum therefore retains the sign
of the curvature and the odd-difference dissipation. Passing to the
full centered stable integral is justified at each positive copy
horizon by the inherited relative-score bound. The OCC diagonal
lower bound transfers to the positive part of this actual integrand,
not just to its larger mark-contrast majorant.

For a product receiver prior mu(dx,dI) tensor r_ell(v)dv, derivatives
of the observed tagged densities can fall on r_ell by integration
by parts. This is valid even for singular spatial mu_i. Relative
first and second scores are consequently available at both ell and
h^(1/sigma), hence at their maximum. The posterior logistic
calculation supplies the extra ambiguity factor in its Hessian.
The centered small-mark estimate and large-mark completed square
then give CBR2.3 after A2/D<=1/4. This argument needs no derivative
or independence of the attached latent multiplier.

The displayed subkernel constant in CBR3 is correct: multiplying
q_(R0,ell) by r_ell cancels c ell^(-d), leaving precisely the lower
bound obtained from |v'-v|<=sqrt(2)(R0+ell)
sqrt(1+|v'|^2/ell^2). Marking this finite subkernel leaves the full
original law unchanged. Its receiver compensator has the stated
product structure. Its lack of increment evenness is harmless only
because it is not subtracted. No positive-age convolution factor
follows, and the note explicitly does not assert one.

CBR4's two additive tagged rates calibrate the larger N budget
correctly: positive-time relative scores bound the curvature budget,
whereas the nonzero constant conditional rate contrast keeps Gamma
and A2 positive as the copied horizon tends to zero. This diagnostic
is not an LSP-readable tagged law or a sharp-profile failure family.

## 2. Count entropy and optional sampling

For a finite counting process of predictable rate at most q, its
exponential compensator gives E exp(theta N_T)<=exp(qT(e^theta-1)).
For the tilted probability B dP/epsilon, the variational/Jensen
inequality and B<=1 give exactly ORT2.2. Choosing
theta=log(1+log(1/epsilon)) yields the claimed
epsilon log(1/epsilon)/log log(1/epsilon) order, with the bounded
epsilon range absorbed into the constant. No count/color
independence is used.

The variable d^u=I+(1-2I)M is a martingale in the retained initial-tag
filtration. For each marked stopping time tau_j, the event tau_j<=T
belongs to its stopping-time sigma field, so optional sampling gives
E[1_(tau_j<=T)d^u_(tau_j)]=E[1_(tau_j<=T)d^u_T]. Summing first over a
finite number of marks and then using the displayed L2 and receiver
integrability estimates proves ORT3.1. The finite channel's
sub-sigma moments and MRP's deterministic logarithmic overshoot
bound pay the sum of receiver overshoots by O(alpha). Cauchy--Schwarz
with the count's second moment pays the terminal overshoot by the
same order. Thus ORT3.4 is a true original-law linear receiver
estimate. Applying the martingale identity to the clipped field
instead would have been invalid; the proof does not do so.

## 3. Scale choice and unclipped trace

Binary I and a receiver mean in [0,1] make absolute averaging exact.
The lower bound for J(a-v) on a in B1, |v|<=R gives ORT4.1. With
epsilon=alpha s/(16p), alpha s<=p, the elementary inequality
log(1-2epsilon)>=-4epsilon proves the stated level-set separation
delta>=exp(-p C1-s/4). The exceptional classifier mass is bounded by
the receiver deficit divided by epsilon, the velocity moment tail,
and the spatial noise tail. Balancing the first two terms gives
theta0=beta/(d+sigma+beta). The noise exponent is positive since
p/sigma>1/4. All choices use the same original law and same marked
channel.

In particular s=L_alpha^2 tends to infinity, satisfies s<=p/alpha
eventually, gives vanishing trace risk, and obeys
alpha^gamma s->0 for every fixed gamma>0. This is a genuine change
in the available finite-alpha quantifiers. It is not a bound at a
fixed s as alpha tends to zero.

On bounded variables the expected conditional variance functional
is Lipschitz in L1 with constant four. Replacing the clipped color
by M adds O(alpha) by its L2 overshoot and uniform L2 norm. This
proves ORT5.1 for the actual unclipped color. An extra observed
record can be ignored by the explicit classifier, provided the
stated spatial-noise moment holds.

## 4. Exact remaining obligation

I also read ARE at frozen blob
`ff2fead31637853bb4174fe3162352e4591fc8cf` in full. ORT resolves its
separate finite-copy-scale affordability problem for the MRP family
and compatible observations. ARE's signed mixed reveal boundary
still remains. Neither small revealed-branch currents, nor the
fresh-source bound only at physical age zero, bounds that interior
mixed contribution. A further actual-evolution estimate is required.
