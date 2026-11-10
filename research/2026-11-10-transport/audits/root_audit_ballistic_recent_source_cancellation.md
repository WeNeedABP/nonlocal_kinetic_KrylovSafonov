# Independent audit of ballistic recent-source cancellation

Date: 2026-11-10 UTC. Auditor: /root.
Verdict: NO_GAP_FOUND in the stated natural-law source estimate and exact
ballistic mixture ledger. The original even-row covariance remains open.

Frozen source: notes/ballistic_recent_source_cancellation_and_full_mixture_current.md,
version 2, Git blob 88882729ae4723847f06e644d59d3a4c33dbae9e.
The complete initial source 092c9d8ddaf50ac85d4d0bca5cac29a160d6bea1
was read and reconstructed; v2's complete line changes were then checked.
They only make the symmetric-PV convention explicit, repair two source
delimiters and record the preserved v1. No estimate was silently revised.

## 1. Exact law and focal estimate

The scope is the NATURAL Student ground-state law, whose complete
large-mark rate is uniformly bounded. The initial tagged phase law is
explicitly m_0 tensor eta. No claim is made here for the fast-weight
law with its unbounded large-mark rate, or for an arbitrary initial
velocity receiver.

On a leg s<=r<=c=s+u, the focal point
X_r+(c+tau-r)V_r has zero continuous flight derivative because
X'=V and the coefficient of V has derivative -1. A jump shifts it
by (c+tau-r)w. For u<=tau<=1, its ratio to the copy width is between
tau^{-1/sigma} and 2tau^{-1/sigma}.

The natural transformed row has a uniformly bounded even small-mark
part and an odd part O(|w|). The L1 first- and second-difference kernel
bounds therefore give C/tau for the entire small-mark generator:
for ell>=1,
|w|min(1,ell|w|)<=min(1,ell^2|w|^2) on |w|<=1.
The large-mark action is bounded by twice the complete large-mark rate.
Both small and large marks are retained; no absolute original first
jump moment is assumed.

Dynkin applied to a bounded convolution test is legitimate after
localization. Its separately unbounded time/flight terms cancel before
estimation. The remaining generator has a uniform bound, and the test
is bounded, so localization and symmetric annuli can be removed.
This proves BSC8 uniformly in the incoming state and measurable row.
It requires no transition density or derivative of that row.

## 2. Product source, current base and seed

From a genuine product start B_{c-u}=m_{c-u} tensor eta, the focal
comparison yields the free observation
m_{c-u}*eta_{tau+u}*k_tau.
The exact dilation derivative of eta_b has L1 norm C/b, so replacing
tau+u by tau costs C u/tau. The same ordinary tagged path couples
m_{c-u} and m_c with expected position displacement at most C u,
by its uniform first velocity moment. The relative smoothing scale
here is tau supplied by eta_tau, not the smaller kinetic copy width.
Its first L1 derivative C/tau pays the last replacement. This proves
BSC14 for u<=tau; the total-mass bound handles older legs.

The actual exponential descendant representation BSC15 retains every
postarrival reset and jump. Its justification conditions on the true
postreset state before compensation. The seed is the actual law mu_c,
not a no-reset law.

Since mu_0=B_0, the identical three-part estimate controls that seed
relative to B_c by C min(1,c/tau). Its coefficient exp(-c/h) costs at
most C h/tau. The exponential age integral also costs at most C h/tau,
because its first age moment is h. Thus

    ||nu_h(c) H_tau-(m_c tensor eta)H_tau||_{col,1}
                                                    <=C h/tau

uniformly in c and 0<h<=tau<=1. This includes c=0 and does not require
a density of m_c. The observed birth coordinates can be retained:
all comparisons are made under the same tagged path and integrated
over those coordinates.

## 3. Source identity and the full current

For Xi_h=(1-h)mu+h nu_h the phase source is B_c-nu_h.
After the SAME ballistic observation, its reverse-time Brier action
at the CURRENT mixture posterior U is exactly
Loss_U(nu_h H_tau)-Loss_U(B_c H_tau).
A loss bounded by one and the preceding colored variation bound
give the absolute estimate C h/tau. No ordinary observed population
is substituted for B_c H_tau, and no posterior refit is needed.

The scalar flight cancellation and the copy generator give BSC22.
The physical natural reset remains part of Q=q g(v+w)/g(v);
the auxiliary source is a separate term, appearing once.
The sign of the covariance term and negative receiving square agrees
with the exact backward-physical / forward-copy perspective identity.

For sigma>=1 the unpaired covariance increment need not have an
absolutely convergent integral. Version 2 explicitly uses symmetric
pairing/PV: the even part multiplies a second difference, the odd
part has the extra O(|w|), and the square is directly integrable.
The inherited TBC positive-floor kernel scores and natural row bounds
therefore justify the L1/perspective chain rule on the mixture.
Its finite count weight and finite signed phase source are explicit.

## 4. Varying age and native faces

The pathwise derivative of the mixture weight is BSC23. Its deterministic
part is nonpositive with absolute value at most one; the expected
nonnegative shot term is 1-(1+c/h)exp(-c/h), also at most one.
Hence E|partial_h W_h|<=2, and the bounded perspective first variation
gives |partial_h r|<=2 for this h-independent observation.

For h(tau)=epsilon tau^M, M>=1, both the complete source C h/tau
and the age derivative 2h' have total variation O(epsilon) on the
whole characteristic, uniformly in its fine floor. There is no R/h
clock in this particular source payment. This is why the earlier
additive h_0 exp(C/h_0) failure does not apply here. A comparison
amplifier from the remaining current is nevertheless still unpaid.

CWF's mixture fidelity and moments are uniform in h, so CBF's
specified normalized-modulus argument gives the stated logarithmic
ballistic fine face for this family, even when h at the fine floor
depends on alpha. At fixed alpha all actual classical/exit errors
are removed with parameters fixed before taking the native diagonal.
The coarse birth weight is exactly one, preserving the separately
assumed positive product-birth overlap.

DOP/TBC's pointwise transformed odd, ratio and full-tail estimates
apply to this same mixture prior. Keeping their exact negative-square
allocation leaves precisely the original even-q covariance in BSC29.
Neither the source variation estimate nor the native field work
pays that term.

## Scope and conclusion

BSC closes the auxiliary ballistic birth/death and varying-age interface
on its stated natural law, with complete source accounting. It is
stronger than merely dropping positive terms to get R/h. It does not
supply a spatial occupation theorem, an independent Borel birth trace,
or a complete Hölder proof.

The apparent product-source negative loss is paired with a recent-death
loss differing by only O(h/tau). It cannot be counted again as a free
physical coercive square. The remaining task is a signed estimate of
the original coefficient covariance together with its retained square
on the CURRENT mixture prior.
