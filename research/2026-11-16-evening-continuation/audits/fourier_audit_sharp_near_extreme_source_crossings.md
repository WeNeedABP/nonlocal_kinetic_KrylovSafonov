# Independent audit of sharp near-extreme source crossings

Date: 2026-11-17 UTC. Reviewer: /root/fourier_contrast.
Candidate: SXC26 v2,
`../notes/native_sharp_near_extreme_source_crossings_and_birth_sink.md`.
Frozen candidate blob: `a652cd34e48468a5a989627f56fd9ab212bf3261`.
Verdict: **NO_GAP_FOUND at the compact-sender, full-receiver,
physical-time-integrated source-age-zero scope.**

The complete v1 (`cac9875023abcec5045fe8d9b8908c57044d41e5`) was
read first. The reviewer requested explicit distinction between source
age zero and a fixed physical time. The exact v2 diff was fetched and
verified: it makes only that scope clarification and records the version.
This audit is saved remotely as a GitHub blob.

The reviewer read the complete STF source
`13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`, both cited SCL sources
`766c76142ace8a00585203303dc942847864ab49` and
`a2c9f6ebbe18ccb00371ececc97d555bc5a2a7ac`, and the complete
CPB/NLA inputs during the preceding RFO audit. WMC's full-tail product
exchange was independently reconstructed. The parent had identified
the exterior-classical issue; this reviewer checked the localized
repair and did not co-derive it.

## 1. Exact sharp coefficient and fixed-alpha classical order

At equal times and fixed position, STF5.1's gauge reduces exactly to
\(|w|\). Its coefficient is one:
\[
 |U_\alpha(t,x,v+w)-U_\alpha(t,x,v)|\le|w|^\alpha.
\]
The forward time/spatial reflection does not change this velocity
increment. STF's nonsharp temporal coefficient is irrelevant here.

For compact senders \(|x|,|v|\le R_\alpha\) and \(|w|<1\), both endpoints
are in the declared approximation box after the fixed-\(\alpha\)
classical index is sufficiently large. The error is the absolute
\(2e_j\), not a new multiple of the Hölder seminorm. Any fixed
polynomial \(R_\alpha=\alpha^{-D}\) is finite when this index is
chosen. No uniform-in-\(\alpha\) approximation rate is needed.

For \(a=a_\alpha<1/8\),
\[
 e^{-4a}\le1-4a+8a^2\le1-3a.
\]
Since \(r_\alpha^\alpha=e^{-4a}\) and \(2e_j\le a/2\), every
\(|w|<r_\alpha\) has raw increment strictly below
\(1-5a/2<1-2a\). A separated clipped crossing forces the RAW values
to differ by at least \(1-2a\). This proves exact exclusion of those
marks at every compact sender, without differentiating \(W_j\).

## 2. Full physical-tail product estimate

On a crossing, at least one endpoint has bit error at least \(1-a\).
The two oriented events are disjoint, so
\[
 J_\alpha(v,v')\le
 \{e_i(v)+e_i(v')\}/(1-a)
\]
is the correct unoriented bound. First use the excluded radius ONLY
at the compact sender, then keep every \(|w|\ge r_\alpha\) and enlarge
the remaining nonnegative sender integral to the full product source.
This order avoids applying the sharp modulus outside its classical
approximation region.

The exact identity
\(\eta(v)Q(v,w)=c_\eta q_s(v,w)g(v)g(v+w)\) and WMC7 then give
\[
 \text{localized trace}\le
 C r_\alpha^{-\sigma}
          \int dt\,\sum_i\int m_i(dx)\int\eta(v)e_i(v)\,dv.
\]
The receiving exchange includes arbitrarily large marks and receivers
outside the approximation box. It uses only the row upper bound and
the full Student convolution, not a receiver cutoff.

NLA9 supplies the last source error after physical-time integration,
by binary affinity of the spatial decoder. Hence the exponent is
\(1-4A\sigma\). For \(A=1/(16\sigma)\), one gets
\(r_\alpha=\alpha^{1/(4\sigma)}\) and the stated
\(C\alpha^{3/4}\) classical limsup. The \(o_j(1)\) term is removed
at fixed \(\alpha\), before multiplication by any subsequent fixed
powers of \(\alpha^{-1}\). A loss between zero and one may multiply
the crossing integrand; no off-crossing jump energy is bounded.

This is a FRESH source-age-zero trace integrated over physical time.
There is no fixed-physical-time estimate in this calculation.

## 3. Coverage and source-clock exponents

The wrong near-bit-band indicator is at most \(e_i/a_\alpha\).
Thus its mass is \(O(1/\log(1/\alpha))\), after the same classical
limit. This is different from the crossing exponent. In particular,
a factor \(h^{-1}=\alpha^{-b}\) does not make this logarithmic
coverage loss vanish.

The source-age clock multiplying the crossing trace itself is paid
when \(b<1-4A\sigma\), before any additional amplification. The
candidate does not spend the same favorable exponent on both errors.
All these statements retain the full unchanged source before any
optional rejection.

## 4. Localized births and the exact sink

The construction rejects only source births outside \(K_R\). Its
linear equation is exactly the full actual generator plus
\(h^{-1}(B-\nu^R)\), minus the age-zero measure
\(h^{-1}\mathbf1_{K_R^c}B\,dt\). If the seed is rejected as well, its
outside measure is a separate initial loss. Descendants are not killed
merely for leaving the compact set later.

The natural spatial moment and the independent full \(\eta\) receiver
give \(\sup_tB(K_R^c)\le CR^{-\beta}\). The sink mass is therefore
\(O(h^{-1}R^{-\beta})\). More explicitly, the difference from the
unrejected recent population is the positive full-law evolution of the
rejected seed plus
\[
 h^{-1}\int_S^t e^{-(t-r)/h}P^*_{r,t}
                         (\mathbf1_{K_R^c}B_r)\,dr.
\]
Conservativity bounds its pointwise mass by \(CR^{-\beta}\);
integration over the fixed strip has the same order. This population
mass bound does not erase the larger source-clock factor in the
signed ledger.

For \(R_\alpha=\alpha^{-D}\), the exact sink condition is
\(D\beta>b\), or \(D\beta>b+K\rho\) when the stated additional
polynomial factor is present. Increasing the compact radius changes
the required classical index but not the coefficient-one small-mark
exclusion. The note correctly keeps this distinction.

The accepted source is not the original full-\(\eta\) product source.
A theorem requiring that product law cannot be applied after dropping
the explicit sink. Nor does small outside-source mass bound its
uncontrolled small-mark crossing intensity. The source-minus-sink
equation is the legal comparison, with all true receiving values.

The result is accepted as a localized quantitative sharp-source
crossing estimate and a complete account of its optional birth
rejection. It does not pay the exterior classical trace, spatial
overlap, or the native old-parent transport/commutator gate.
