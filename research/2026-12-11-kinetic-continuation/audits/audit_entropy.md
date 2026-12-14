# Review of the finite stable receiving estimates FRT39 and NRT39

11 December 2026 UTC. Reviewer `/root/gates`.

**CANDIDATE_VERSION**

- FRT39, `finite_receiver_transfer.md`, blob `3bc221cbfe11a5056e071545d7308b4f631c0d82`.
- NRT39, `natural_scale_finite_receiver_transfer.md`, blob `df5aa6515ff336828c118b16ce07293acf62e054`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE**. Separate worker, same project
context. I read both exact files, checked their Git blob hashes and
reconstructed the argument. Written review only.

**VERDICT**. NO_GAP_FOUND in both stated static lower bounds, including
the paired negative-part estimates and the additional energy price in
the receiving-amplitude form.

**SCOPE_CHECKED_AND_NOT_CHECKED**. Two finite positive tagged measures,
one positive-definite Gaussian covariance, two one-hot targets, and the
same optimized output at all canonical receivers. The physical amplitude
form uses the literal values at each receiving phase. The estimates
use the evenness of each row at its own sender and an upper intensity
bound. No symmetry between phases is needed. The immutable-tag result
does not pay for a changing physical field. The amplitude result adds
one \(k\)-fold native jump energy. I did not verify any new law
construction, time-dependent envelope differentiation, covariance
payment, stopped deaths, or Hölder conclusion.

**ISSUES**. No defective step found in this scope. The remaining issue
for a history argument is quantitative. When \(\Gamma=p\Sigma\) and
\(k\ge1/p\), NRT39 bounds the debit by
\(C\Lambda\|\Sigma^{-1/2}L\|^\sigma Z\ell^{\sigma/2}\), where
\(\ell=\log[e(k+2)U/Z]\). Its coefficient need not be small. It leaves
all time-dependent debits outside the stated physical mark untreated.

## Sources and normalizations

The base is `7d34b41dbbc504cb095077e75e19969dcf56d579`, under
`research/2026-11-24-two-slot-reserve/`. I checked these sources.

- WCM38, `notes/transfer_weighted_carrier_moreau_exact_current_and_law.md`,
  `907571e07a7901c9c772233e6f7481659d82c686`, W1–W6 and W8–W10.
- GEM38, `notes/reserve_one_hot_gap_entropy_and_influence_moments.md`,
  `89dda5e0947580561628fca950defa862ca0d020`, G1–G7 and G12–G19.
- NCB38, `notes/reserve_canonical_influence_negative_curvature_and_noise_entropy.md`,
  `5b490cc8c894ce5d35d7b989d4a28ae83e041cd2`, section 1.

I compared the matching reviews in `audits/`, with blobs
`85cef72f9e38639afd7fdb334383e2c731aa84d5`,
`8b8a0868fae41e4c3b55ec6708a2a1f84ff496c0` and
`fea73146a8d28561c64aa08e08d1527fa9983abb`, respectively.
The new argument does not integrate NCB's Hessian inequality against
translated measures.

Here is a direct check of the variational interface. Let \(U=\sum_i
\nu_i(1)\), \(P=K*(\nu_0+\nu_1)\), \(0<p\le1/4\), \(m=2/p\),
\(k\ge1\), \(t_0=k/(k+1)\), \(c=1/t_0\). The WCM functional minimized
over active decisions \(s_i\) is
\[
 c\sum_i\left[
 \int P\left(\frac{K*(s_i^m\nu_i)}P\right)^p+
 k\int(1-s_i)^2d\nu_i\right].
\]
Its minimum is \(U+Z\). One may minimize on \(0\le s_i\le1\).
The first integrand divided by \(P\) is a squared conditional
\(L^m\) norm, hence convex. Strong lower semicontinuity on this
bounded box in \(L^2\) follows from almost everywhere subsequence
convergence and bounded convergence. Weak compactness and the strictly
convex quadratic give a unique optimizer up to null sets. Neither slot
vanishes identically, by testing a small constant in that slot.

A positive portion of each optimized mass lies on a compact set. This
gives a Gaussian lower bound on the colored convolution, while \(P\)
is globally bounded. The negative-power backprojection therefore has
Gaussian decay in its integrand on source compacts with remaining
quadratic coefficient \(p>0\), also after differentiation. Equivalently
one may freeze the optimal output in the joint Young formula G12 and
minimize the strictly convex scalar problem separately at each source.
The scalar Euler equation holds almost everywhere on the original tag
and defines a smooth extension everywhere. For \(M_i=\mathop{\rm ess\,sup}
s_i>0\), the unnormalized backprojection is at least \(M_i^{2-m}\).
Taking the essential supremum in
\(1\ge s_i+M_i^{2-m}s_i^{m-1}/k\) gives \(M_i\le t_0\).

Set \(b_i=s_i/t_0\), \(R_i=K*(b_i^m\nu_i)/P\) and
\(B_i=K*R_i^{p-1}\). With \(N_i=1+k(1-b_i)\), the normalized Euler
equation is \(B_i=b_i^{1-m}N_i\). Since \(B_i\ge1\), also at inserted
phases \(0<b_i\le1\). In particular \(a_i=b_i^mB_i=b_iN_i\), which
is a scalar tilt, distinct from the physical weight \(v_i^2\).
Young's inequality in G12 plus \(c[s_i^2+k(1-s_i)^2]\ge1\) and the
positive other slot give \(h_i>0\). Testing \(s_i=t_0\) gives \(Z\le U\).
W5 gives \(h_i\le6k\).

The Euler equality and Fubini give
\[
 Z=k\sum_i\int(1-b_i)d\nu_i,\qquad
 \sum_i\int P R_i^p
 =U+(1-1/k)Z-k\sum_i\int(1-b_i)^2d\nu_i.
\]
Writing \(H=(R_0+R_1)^p\), \(O=R_0^p+R_1^p-H\), conditional power
means give \(\int PH\ge\sum_i\int b_i^2 d\nu_i\).
Thus \(\int P(1-H)\le2Z/k\), \(\int PO\le2Z\),
\(0\le O\le\min_i R_i^p\le H\le1\).
For the only binary entropy input, the smaller fraction
\(q=\min R_i/(R_0+R_1)\) obeys
\(q^p+(1-q)^p-1\ge(1-2^{-3/4})q^p\).
The larger powered fraction's entropy is at most \(q\). Factoring out
\(H\) now bounds the sum of the two entropies by
\(2(1-H)+3O\log(e/O)\). Integration and concavity prove
\(\sum_i\int PR_i^p(-\log R_i^p)\le C Z\ell\).

## A direct reconstruction of FRT39

At an old sender \(z\) write \(\xi=\Gamma^{-1/2}(y-z)\),
\(u=\Gamma^{-1/2}Lw\), \(r=|u|\), \(X=u\cdot\xi-r^2/2\).
The Gaussian at the receiver equals the old Gaussian times
\(\exp X\). Use \(d\mathcal B=d\nu_i(z)K(y-z)dy\) summed over tags.
Put \(W=O-(1-H)\), \(D_i=R_i^{p-1}-1\),
\(d\lambda=p b_i^m D_i\,d\mathcal B\). Then
\[
 \int |W|d\mathcal B\le4Z,\qquad
 \lambda(1)\le(p+2/k)Z,\qquad
 \int e^{p|\xi|^2/4}d\lambda\le C_n pU .
\]
Indeed \(a_i-b_i^m\le(k+m)(1-b_i)\). Also
\(\int(b_i^m R_i^{p-1})^{1/(1-p)}d\mathcal B\le2U\), since
\(b_i^{m/(1-p)}\le b_i^m\) and each tag then integrates to \(U\).
Hölder with the Gaussian exponential proves the third estimate.

For \(J(l)\) the scalar minimum in FRT39 and
\(\epsilon=1/(m-1)\), implicit differentiation gives
\(J''\ge-\epsilon J'\) and \(J'(\log B_i)=p t_0^2 a_i\).
Integrate the monotonicity of \(\exp(\epsilon l)J'(l)\) in either
direction. Jensen applied to \(t^{-\epsilon}\) with atom \(1/B_i\)
at \(1\) and remaining weights \(KD_i/B_i\) at \(\exp X\) gives
\[
 c[J(\log B_i')-J(\log B_i)]
 \ge t_0\int K p b_i^mD_i\frac{1-\exp(-\epsilon X)}{\epsilon}.
\]
Here the prime uses the true receiving minimizer for the old output.

For \(r\le1/\sqrt\ell\), subtract the linear terms. Taylor's formula
bounds the remainders by \(C r^2(1+T^2)\exp(T/\sqrt\ell)\) in
the ordinary and tilted measures \(|W|d\mathcal B,d\lambda\), with
\(T=|\xi|,\sqrt p|\xi|\) respectively. Splitting at \(4\sqrt\ell\)
bounds the integrated errors by \(C_n r^2 Z\ell\). On the tail the
integrand after removing \(Cr^2\) is bounded by
\(C\exp(-2\ell)\exp(T^2/4)\). The linear term has the correct
source sign \(+u\cdot\xi\).

As an independent check on G17–G19 in this use, the squared slope
divided by \(k\), integrated at the old sources, is at most
\(C_n Z\ell\) directly. For \(K*W\), apply Cauchy with
\(\int K|W|\le1\). For the tilted scalar slope use
\(\int K p b_i^m D_i\le p a_i\le2pk\), followed by the preceding
bound on \(\int p|\xi|^2d\lambda\). Thus the needed slope estimate
does not require any source position moment.

## Most fragile step reconstructed — retaining the larger radius in NRT39

Put \(\delta=p+1/k\). The ordinary shift estimate for \(W\) alone
need not persist to \(r=1/\sqrt{\delta\ell}\). Two different
comparisons handle this.

**Overlap.** At an output \(y\), let \(m_P,m_i\) be the conditional
means of \(-\xi\) in the ordinary and \(A_i=PR_i\) posteriors.
Let \(D=\log E_P[\exp(|\xi|^2/4)\mid y]\). Its exponential has
\(P\)-integral \(2^{n/2}U\). Since each colored prior is dominated
by the ordinary prior, Jensen gives
\(|m_i|^2\le4(D-\log R_i)\), \(|m_P|^2\le4D\).

The log ratio for \(P(y+\Gamma^{1/2}u)/P(y)\) is at most
\(u\cdot m_P-r^2/2+C(1+D)r^2\). To check uniformity in \(u\),
symmetrize the centered generating function with an independent
conditional copy \(\xi'\). The difference \(V=\xi'-\xi\) satisfies
\(E\exp(|V|^2/[8(1+D)])\le e^2\), by the squared triangle inequality
and conditional Jensen. In the even moment expansion use
\((2j)!\ge(j!)^2\) to obtain a bound
\(\exp(8e^2(1+D)r^2)\). The log ratios for the two \(A_i\) have
lower bounds \(u\cdot m_i-r^2/2\) by Jensen.

The numerator \(A_0^p+A_1^p-(A_0+A_1)^p\) is increasing separately
in both inputs. Factor out the old smaller slot \(A_i^p\), write
\(x=\log(A_j/A_i)\ge0\) and set
\(\chi(x)=\log[1+e^{px}-(1+e^x)^p]\). The subtracted expression
\(e^{px}[(1+e^{-x})^p-1]\) for \(x\ge0\) is at most
\(p e^{-(1-p)x}\); its first two derivatives have the same bound
up to constants. The symmetry
\(\chi(-x)=\chi(x)-px\) therefore gives
\(|\chi'|\le Cp,\ |\chi''|\le Cp e^{-(1-p)|x|}\).
For a change \(v\), the linearization error is bounded by
\(Cp v^2/(1+x)\), using the derivative bound for \(x>1\) and
\(|v|>x/2\), and the second derivative otherwise. Thus crossing the
ordering of the slots causes no extra term. Combining the log
comparisons cancels the common Gaussian quadratic term. With
\(v=u\cdot(m_j-m_i)\) and \(\exp t\ge1+t\), the overlap has slope
\[
 Q=O[p(m_i-m_P)+\chi'(x)(m_j-m_i)]
\]
and a one-sided error at most
\(Cp r^2 O[1+D+|m_j-m_i|^2/(1+x)]\).
The denominator \(1+x\) matters. It permits
\(-\log R_i=x-\log R_j\) to be used with
\[
 \int P O(-\log R_j)
 \le(\log2)\int PO+p^{-1}\int PH(-\log H)
 \le C Z+2Z/(pk).
\]
Also \(\int PO(1+D)\le C_n Z\ell\) by the exponential moment
and the split at \(2\ell\). Hence the integrated error is at most
\(C_n\delta r^2 Z\ell\). For the squared slope one can use both
slots' entropy bounds above, obtaining \(\int P|Q|^2\le C_n pZ\ell\).
Changing the output variable in the receiving convolution now
integrates these estimates against the original \(P\) by Fubini,
and Jensen passes the squared slope estimate to the senders.

**Scalar part.** Write \(C_0=t_0(1-p)\), \(l=\log B_i\),
\(G(l)=c[J(l)-J(0)]\). The exact expression is
\(h_i=C_0K*O+G(l)-C_0K*(1-H)\). For the tilted Taylor bound one
has \(\epsilon r^2\le1\) and
\(\epsilon r|\xi|\le \sqrt p|\xi|/\sqrt\ell\) throughout the
larger radius. Repeating the same moment split with
\(\lambda(1)\le2\delta Z\) and exponential moment \(\le C_n pU\)
gives integrated error \(\le C_n\delta r^2 Z\ell\) and integrated
squared slope divided by \(k\) at most \(C_n\delta Z\ell\).
Up to \(r=1/\sqrt\ell\), use the ordinary shift for \(1-H\)
with mass \(\le2Z/k\), and \(\exp(-2\ell)U\le Z/k\).

For \(1/\sqrt\ell<r\le1/\sqrt{\delta\ell}\), whenever nonempty,
Jensen gives \(K*H\ge B_i^{-p/(1-p)}\) at every receiver. Define
\(S=G-C_0(1-e^{-p l/(1-p)})\). Direct substitution of
\(B_i=b_i^{1-m}N_i\) gives
\[
 \frac{S'}{G'}=1-(b_i/N_i)^{1/(1-p)}\in[0,1].
\]
This is increasing in \(l\), so \(S\) is convex as a function of
\(G\). Its tangent bound applies in both signs of the finite
displacement. At the receiver use this support, at the sender the
exact expression. The cost after dropping the favorable
\(C_0K*(1-H)\) at the sender is only \(G-S\), whose integral is
\(\le C(1+pk)\sum_i\int(1-b_i)d\nu_i\le C\delta Z\).
Here \(e^{-pl/(1-p)}=b_i^{(2-p)/(1-p)}N_i^{-p/(1-p)}\).
The medium radius pays this cost because \(\ell r^2>1\).
The tangent factor is evaluated at the sender, so its linear term
remains odd. In particular no uncontrolled shifted negative Gaussian
convolution was bounded by an old-prior integral.

## Receiving amplitude and stable integration

Expanding W9 at a single slot gives exactly
\(v'^2 h'-2vv'h+v^2h\). Add \(k(v'-v)^2\). For a lower comparison
\(h'\ge G_*=\max(0,h+A-e)\) with odd linear \(A\) and \(e\ge0\),
minimization over the receiving amplitude gives
\[
 v^2[(G_*-h)-(G_*-h)^2/(G_*+k)].
\]
If \(G_*<h\), then \(h-G_*\le |A|+\min(e,h)\). Otherwise
\(G_*-h\le|A|\). Thus this expression is at least
\(v^2[A-13e-2A^2/k]\) since \(h\le6k\).
For large marks \(G_*=0\) gives at least \(-7v^2h\).
All these bounds use the actual receiving coefficient \(v'^2\)
before minimization. The immutable-tag bound needs no such energy
or minimization.

Even rows cancel \(A\) only after pairing at the same source. The
integrated paired negative part is bounded at each \(w\) by
\(C_n\Lambda Z\min(1,\eta\ell\|\Gamma^{-1/2}L\|^2|w|^2)\),
where \(\eta=1\) for FRT39 and \(\eta=\delta\) for NRT39. The
polar integral against \(|w|^{-d-\sigma}dw\) converges for
\(0<\sigma<2\), with factor
\((\eta\ell)^{\sigma/2}\|\Gamma^{-1/2}L\|^\sigma\).
If \(L=0\) the current vanishes. A divergent positive part is
compatible with the asserted extended inequality. This closes
the static receiving comparison and leaves the history problem open.
