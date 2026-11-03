# Uniform linear reference Kato is exactly a bounded action density

Date: 3 November 2026. Author: `/root/communication`.
Status: complete elementary scope clarification; independent audit requested.

EHT gives the endpoint both under a uniformly bounded quadratic
action density and under a uniform-in-start LINEAR reference
Kato bound. In the stated additive-reference setting those two
conditions are equivalent up to the usual null-set convention.
The latter wording is an equivalent formulation, not a strictly
larger coefficient class.

## LKB1. Exact statement

Let \(R_{t,u}\) be the deterministic additive kinetic evolution
used in KQH, with measurable time/mark coefficient
\(a(t,w)\in[\lambda,\Lambda]\), even in the mark. Let \(b\ge0\)
be Borel on spacetime and phase; it need not initially be locally
integrable. Suppose, uniformly over every permitted starting
time and phase,
\[
             R\text{-}E^{t,z}\int_0^u b(t-r,Z_r)\,dr
                            \le B u,\qquad 0<u\le u_0 .
 \tag{LKB1}
\]
Then \(b\le B\) almost everywhere on the corresponding interior
Lebesgue spacetime/phase domain.

Conversely, \(b\le B\) almost everywhere gives (LKB1), because
the exact additive reference has absolutely continuous
positive-time phase laws and hence occupation law. The value
at the initial single time is immaterial. Thus the equivalence
has the SAME constant \(B\), with the established null-set
representative convention.

For a uniform bound \(Bu^\theta\) with \(\theta>1\), the same
argument instead gives \(b=0\) almost everywhere. This explains
why the nontrivial power-Kato range is at most one.

## LKB2. The additive spacetime evolution has an L1-continuous adjoint

Define
\[
 (P_u g)(t,z)=R_{t,u}[g(t-u,\cdot)](z).
\]
For each fixed time and realization of the additive noise, the
phase map from initial to final coordinates is affine with
determinant one:
\[
                  (x,v)\longmapsto
                  (x-uv-I_u,\ v+L_u).
\]
The noise law may depend on the entire calendar-time coefficient
profile, but does not depend on the starting phase. Hence
\(P_u\) preserves Lebesgue measure in spacetime/phase, after
the harmless global extension needed to define the time shift.
Its adjoint \(P_u^*\) is positive.

For every compactly supported smooth \(\phi(t,x,v)\),
\[
                        \|P_u^*\phi-\phi\|_{L^1}
                                     \longrightarrow0
                           \quad(u\downarrow0).
 \tag{LKB2}
\]
Here is a direct justification. The adjoint is the average of
the inverse affine phase map, together with the shift by \(u\)
in time. That inverse consists of the measure-preserving free
streaming map and an additive phase translation. Free streaming
and time translation tend to the identity in \(L^1\) on a smooth
compact test. The original upper-row maximal estimate makes
the velocity and integrated-position translations tend to zero
in probability, uniformly over calendar times on a compact.
Translation is continuous in \(L^1\), uniformly for the compact
smooth time family, and its error is bounded by twice the
\(L^1\) norm. Splitting into small and large random translations
therefore proves (LKB2) by bounded convergence. No velocity
moment or derivative of the coefficient is used.

If only an interior time interval is under consideration, take
\(\phi\) supported a positive distance from its endpoints and
then take \(u\) smaller than that distance. The same argument
is local on the desired interior domain.

## LKB3. Truncation removes any integrability assumption on b

Let \(b_N=\min(b,N)\). Positivity and (LKB1) imply, for every
nonnegative compact smooth \(\phi\),
\[
 \frac1u\int_0^u\int \phi\,P_r b_N\,dt\,dz\,dr
                                      \le B\int\phi .
\]
Move the additive operator to its adjoint:
\[
 \frac1u\int_0^u\int b_N\,P_r^*\phi\,dt\,dz\,dr
                                      \le B\int\phi .
 \tag{LKB3}
\]
The difference between the left side and \(\int b_N\phi\)
is bounded by
\[
 \frac N u\int_0^u\|P_r^*\phi-\phi\|_1\,dr,
\]
which tends to zero by (LKB2). Consequently
\(\int b_N\phi\le B\int\phi\) for every such \(\phi\).
This gives \(b_N\le B\) almost everywhere. Letting \(N\to\infty\)
gives \(b\le B\), without ever assuming \(b\in L^1_{\rm loc}\).

Under \(Bu^\theta\) with \(\theta>1\), the right side of
(LKB3) is \(B u^{\theta-1}\int\phi\), which tends to zero.
Then every \(b_N\) vanishes almost everywhere.

## LKB4. Implication for the research results

Apply this with the actual quadratic row discrepancy
\(b=\int|k-a|^2d\nu\). EHT's linear-Kato endpoint is the same
coefficient class as its uniform essential action-density
endpoint. The sublinear positive-power classes used by
KIB/QKM and the RKE/SKE counterfamilies are strictly broader;
their action density may have unbounded essential supremum.

This equivalence uses uniformity over the starting phase and
time and the deterministic additive reference. A mere
unconditional expectation bound for one existing actual law
does NOT imply an essential pointwise coefficient bound, and
is not covered by this statement.

Exact dependencies:
KQH `communication_reference_kato_quadratic_holder.md`,
`e73a5d4ce6ca4801ca17d75a5edf3389830396ff`;
EHT `communication_weak_tail_endpoint_holder.md`,
`4308912ef90a1fefba7e82ff06bc8e6c334bd52b`.
The proof above is a direct positive-semigroup/adjoint argument.

