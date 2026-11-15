# Root audit of the degrounded forward comparison

Date: 2026-11-15 UTC. Auditor: `/root`.

Audited source: `../notes/spatial_degrounded_forward_comparison_and_posterior_refit.md`,
DPR version 1, Git blob `0ab6fc70c9513878c7310e5d66fcce354c24391e`.

Verdict: **CHECKED / NO_GAP_FOUND in DPR1--22 in their stated scope.**
The complete source was read, and the conjugation, posterior row,
entropy signs, source terms, and actual-current mismatch were independently
rederived. This is an auxiliary same-law reduction, not closure of QSD20.
The auditor authored neither DPR nor QSD; the exact QSD source and its
full native semimartingale argument were independently checked earlier in
this run. NLA's product ground identity and GSL's actual later sources
were reopened at the stated versions during the CRF/QSD checks.

## 1. Finite inverse-ground measure

The source receivers have the literal density eta=r_0 g/a_0. Under
NLA's ground change, multiplication by 1/g at the final point cancels
the final ground and leaves a_0^-1 times the original-law bounded
potential exponential. This works uniformly in the ACTUAL source
position. Increasing truncations justify the unbounded test, without
an unproved natural 1/g moment. Integration of the finite source rate
and bounded clock gives finite total mass for m=Omega/g.

Testing the natural equation with phi/g yields
L_q^g(phi/g)=g^-1 L_q phi-(phi/g)V_q^g. Transport does not differentiate
g, so the bounded reaction is C0-V_q^g with the sign stated in DPR5.
The transformed source is exactly the old spatial source marginal
times r_0(v)dv. There is no replacement of the parent marginal or path
law in this calculation.

## 2. Free coordinates and posterior regularization

For a=x-rv, a physical velocity mark acts by (-rw,w). The sheared
physical point (x-(T-r)e,v+e) has free coordinates (a-Te,v+e), a
constant translation E. Hence n_e=(S_-e)#m has the row qbar(y+E,w),
reaction c(y+E), and the pushed source, with precisely the signs in
DPR7--8.

Convolving L_q^*m puts k_epsilon*(qm) in each incoming/outgoing
coefficient numerator. Dividing by the positive m_epsilon gives the
posterior row in DPR9, which stays between lambda and Lambda and is
even in w. The Student kernel's derivative bounds apply to both
numerator and denominator, giving the stated quotient derivative
bounds without any derivative of q. The same calculation under the
shifted prior gives b_epsilon(y,w)=a_epsilon(y+E,w).

The paired small-mark convolution is controlled in L1 by the second
kernel derivative and integral |w|^2 nu(dw); its large-mark part uses
only finite mass. Time is on a bounded strip, so ell_r has uniformly
bounded norm. Thus the asserted L1 forward equations are legitimate;
no projected Markov existence or uniqueness theorem is needed.

## 3. Entropy and both sources

The Student translation inequality integrates against the same
positive latent measure and gives the pointwise ratio bound, including
for singular measures. Equal translated masses then give DPR13.
For H(m|n), differentiating against the two forward equations gives
L_a log(m/n) tested under m and L_b(1-m/n) tested under n. Combining
them gives exactly a log r_w+b(1-r_w), hence -D+K with the signs in
DPR15. Evenness cancels the first small-mark term in K. Fixed positive
epsilon and bounded e give the relative derivative and ratio bounds
needed for the paired limits; D is nonnegative and integrable.

The two reactions need not agree. Their absolute contribution is
bounded by C(H+m(1)+n(1)), using the pointwise bound on |m log(m/n)|
and the mass difference. The two source terms are not zero and have
no assumed favorable sign. Maximizing B0 log R+B1(1-R) over R>0 gives
exactly the source entropy upper bound in DPR16. The zero-mass initial
face follows by the mass-times-log translation bound. The full-shear
endpoint entropy has finite stable average; DPR correctly declines
to infer separate integrability of all signed bulk/source terms from
this fact.

Choosing a fixed bounded auxiliary shear set is legitimate: the
positive source proof only needs a sufficiently large bounded common
shear range, and every fine error is dominated by the original full
positive auxiliary average. This does not truncate physical marks or
future paths. It gives the stated finite-e integrated entropy identity.

## 4. The actual QSD row is different

Convolving the actual action of qbar_e against m produces
E_m[qbar(z+E,w)|output], not E_n[qbar(z+E,w)|output]. The exact latter
quantity is b_epsilon. Subtraction therefore leaves precisely the
posterior-prior difference in DPR20--21. The total-variation bound
has constant Lambda-lambda under the usual sup-event convention.
Finite output entropy does not control the conditional latent priors:
disjoint singular latent supports remain possible after positive
convolution. DPR does not mistake that generic example for a native
counterexample.

The QSD test is a particular native paired-integrable square, not an
arbitrary smooth convolution. Passing DPR19 to that test needs a new
trace or conditional-variance estimate. The note retains this second
obligation explicitly. The likelihood Young bound would integrate a
nonvanishing row discrepancy over an infinite small-mark measure and
is not a justified finite replacement for the paired expression.

## 5. Fidelity and remaining gate

CRF supplies a compact-restart estimate from ACTUAL raw-profile error;
LFB supplies a classifier/Brier budget under its specified same-law
observation. Neither converts the latter into raw translated-profile
error. DPR22 is valid by testing conditional variance against E[I|Y]
and using the squared triangle inequality. Applying it to other
quantities or changed priors creates additional terms that are not
silently deleted.

The surviving task is an estimate of the actual posterior refit and
same-field trace using the positive QSD square S_a and literal source
potentials. No such estimate, nor a complete target proof, is claimed
by the audited note.
