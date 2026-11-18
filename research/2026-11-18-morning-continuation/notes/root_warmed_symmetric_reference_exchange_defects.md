# The Hölder estimate from critical exceptional sets of the velocity exchange defect

**XSW29 v1, 18 November 2026.** In WRC29 one may replace the additive
reference premise with a localized condition on the defect under
exchanging the two physical velocities. The reference in the proof is
the exchange-symmetric part of the measured coefficient. It can have
arbitrarily rough dependence on phase, time and mark, and may itself
lack increment evenness. The true row still satisfies the exact original
increment evenness.

## Statement

Write \(q(t,x,v,w)=|w|^{d+\sigma}K(t,x,v,v+w)\), \(\sigma=2s\),
\(D_{\rm ph}=d(2+\sigma)\), and keep the original domains and classical
convention. At bases where both \(v\) and \(v+w\) belong to \(B_1\),
consider the scalar exchange defect
\[
 \Delta_{\rm ex}(t,x,v,w)=q(t,x,v,w)-q(t,x,v+w,-w).
\]
For almost every \(t,0<|w|\le1\), suppose that except on
\[
 E_{t,w}\ \cup\
 \{(x,v): e_{t,w}\cdot x+b_{t,w}\cdot v\in S_{t,w}\},              \tag{1}
\]
the bound \(|\Delta_{\rm ex}|\le D_1 |w|^\eta\) holds at almost every
eligible phase. Here \(|E_{t,w}|\le D_0 |w|^{D_{\rm ph}}\),
\(|e_{t,w}|=1\), \(|S_{t,w}|\le D_0 |w|^{1+\sigma}\), with measurable
data as in WRC29, \(D_0,D_1<\infty\), and \(\eta>\sigma/2\).
One may set \(D_1=0\). There is no corresponding condition on large
marks or on marks from an eligible base to an exterior velocity.

Then the requested local Euclidean Hölder estimate holds, with constants
depending only on the structural tuple and \(D_0,D_1,\eta\). At fixed
mark, the whole coefficient may vary arbitrarily even away from (1)
provided its *exchange defect* there obeys the stated bound.
In particular one need not prescribe an additive multiplier or bound
the oscillation of the coefficient between distinct positions.
The restriction on \(\Delta_{\rm ex}\) is additional to the exact target.

## Local extension and reference process

All calculations may be performed on a normalized comparison cylinder
in the full-tail oscillation iteration of TRA29. Changes to kinetic
units of radius \(r\le1\) keep (1) invariant as in WRC29 and replace
\(D_1|w|^\eta\) by \(D_1r^\eta|w|^\eta\) on normalized small marks.
On this unit cylinder choose a smooth compact phase cutoff \(\chi(x,v)\)
equal to one on the inner three-quarters box, supported with a fixed
margin to the boundary where the equation is known. Define globally
\(q^g=\lambda+\chi(q-\lambda)\), using \(\lambda\) off that region.
It remains even at every base. Define its exchange-symmetric multiplier
\[
        m(t,x,v,w)=\tfrac12[
           q^g(t,x,v,w)+q^g(t,x,v+w,-w)].                          \tag{2}
\]
The physical kernel with multiplier \(m\) has the same value under
\((v,v')\leftrightarrow(v',v)\); its bounds are \(\lambda,\Lambda\).
For \(|w|\) below half the cutoff margin, if either of the two cutoff
values is positive both relevant velocities are in the equation region
and the position is in its interior. Adding and subtracting one cutoff
factor gives, off (1),
\[
        |m-q^g|\le C(D_1|w|^\eta+|w|).
\]
If neither is positive the difference vanishes. Marks outside this
fixed small ball have finite total intensity. Thus the square of
the ordinary error away from (1) is integrable against \(dt\,d\nu\)
over a time interval of length at most one, uniformly in the normalized
cylinder. The full inequality remains true after a further scaling
to units of duration \(H\le1\), including a uniform bound for its
integrated square. Equivalently estimate the small power in the
original normalized variables and use invariance of \(dt\,d\nu\).
For normalized marks of size up to one the transformed critical
sets retain (1). Zero phase-volume exceptions are immaterial in the
reference part below.

For a physical positive inner cutoff \(\delta\), replace both rows by
the same constant \(\lambda\) on \(|w|<\delta\); write \(q^\delta\)
and \(m^\delta\) for the resulting global rows. The reference stays
exchange-symmetric. Each evolution can be realized with a constant
isotropic stable driver of multiplier \(\lambda\), plus bounded-rate
proposals of the nonnegative residual on \(|w|\ge\delta\). For the
reference the latter are ordinary finite jumps, without adding any
drift compensation to them. In particular no uniform canonical drift
bound on \(m^\delta\) is required. At the true row the annular first
moments cancel by its original evenness. At a restart both use their
specified time-dependent Markov kernels. Both transition laws from each
deterministic phase have densities for positive elapsed time at fixed
cutoff: condition on the independent exterior proposal times and use
the final, positive-length interval of the independent additive driver.
The same mass property holds at the actual warm-up switch.

The stochastic kernel of the finite-perturbation reference agrees
almost everywhere in the base with the fundamental solution of the
symmetric variational equation for \(m^\delta\). Here is a direct
identification. In the forward PDE mapping earlier data to later
values, the unperturbed transport-plus-stable propagator is the
backward-flight expectation with \(X'=-V\) in elapsed time. The
remaining bounded spatial-velocity operator \(B_\delta(t)\) has kernel
bounded by \(C 1_{|w|\ge\delta}|w|^{-d-\sigma}\). Schur bounds give
\(\|B_\delta(t)\|_{2\to2}\le C_\delta\), and the same holds on
\(L^\infty\). Choose one constant-rate proposal clock above the
total residual intensity. At each proposal its averaged update is
\(I+B_\delta(t)/C_\delta'\). The Poisson time-ordered series, or
conditioning on the first elapsed proposal, yields the unique mild
bounded-perturbation evolution on \(L^2\) for data in
\(L^2\cap L^\infty\). In the variational equation the same residual
is a bounded \(L^2\) right-hand side. Duhamel's formula for the
constant kinetic stable propagator gives the same mild solution
(alternatively uniqueness follows by the energy inequality with the
bounded perturbation). Thus the transition and the cited fundamental
solution agree for the \(L^2\) data, and a countable determining class
identifies the kernels for almost every base. The finite proposals
cost \(C_\delta\) only in this identification, not in any uniform
estimate below.

## Reference estimates after a true warm-up

Use (1.3) and Theorem 1.1 of Auscher–Niebel, *Existence and upper
bounds of fundamental solutions to kinetic equations with rough
non-local diffusion*, arXiv:2610.06214v2. Their normalization has
\(2\,\mathrm{PV}\int(f(v)-f(v'))k\,dv'\); use
\(k=\tfrac12 m^\delta |w|^{-d-\sigma}\), \(\beta=\sigma/2\).
For each pair of times of distance \(\tau>0\), their bounds (1.4)–(1.5)
give, for almost every late base \((x,v)\) and earlier endpoint \((y,w')\),
\[
 p\le C\tau^{-Q} P(B)\int_0^1 P(A-lB)\,dl,\qquad
 P(z)=(1+|z|)^{-d-\sigma},\quad Q=D_{\rm ph}/\sigma,
\]
where \(A=(x-y-\tau w')/\tau^{1+1/\sigma}\) and
\(B=(v-w')/\tau^{1/\sigma}\). This is an upper bound: their first
factor \((1+|A|+|B|)^{-d-\sigma}\) was enlarged to \(P(B)\).
For estimates using only pointwise velocity decay, the same formula
also gives \(p\le C\tau^{-Q}(1+|v_1-w'_1|/\tau^{1/\sigma})^{-1}\).
The data at the true warm-up have an absolutely continuous phase
law, so the exceptional late bases carry no mass. All time
integrations use ordinary Lebesgue time.

Specifically work in a short duration \(H\) scaled to one, with raw
PDE endpoint time \(-1\) in these units. Make the common switch at
time \(-\epsilon\), \(0<\epsilon<1/8\) structural and fixed below.
The two starts lie within duration \(\epsilon/2\) of zero, and in
a correspondingly small box. Both *actual* warm-up durations are in
\([\epsilon/2,\epsilon]\). WRC29's scalar dispersion gives
\(Cr^\kappa\) concentration for every velocity coordinate or affine
projection with unit spatial normal and arbitrary velocity coefficient.
The constant may depend on this fixed \(\epsilon\). Under the
subsequent reference evolution the full phase density is bounded by
\(C_\epsilon \tau^{-Q+\kappa/\sigma}\), by the velocity-tail bound
above and the same dyadic sum as in WRC29.

For the scalar projection, at each fixed initial phase change earlier
endpoint variables to \((A,B)\), of Jacobian \(\tau^Q\). The majorant
is now a positive integral against the *independent integration
variables* \(B\) and \(Z=A-lB\) with weights \(P(B)P(Z)\,dB\,dZ\,dl\).
The earlier output \(e\cdot y+b\cdot w'\) equals
\[
 e\cdot x+(b-\tau e)\cdot v+
 \tau^{1+1/\sigma}\{[(1-l)e-b/\tau]\cdot B-e\cdot Z\}.
\]
The one-dimensional marginal of \(P(Z)dZ\) is bounded by
\(C(1+|u|)^{-1-\sigma}\). For each fixed \(l,B\) use the warm-law
dispersion of \(e\cdot x+(b-\tau e)\cdot v\) with an arbitrarily
translated center. Dyadic summation as in WRC29 gives density at most
\(C_\epsilon\tau^{-(1+1/\sigma)(1-\kappa)}\) for the scalar
output. No product decomposition of the true reference path was
assumed. These two density bounds inserted into the exact integrals
of WRC29 (4) bound the reference-side squared discrepancy on (1).
The complement and the large marks were already controlled. The
finite-jump likelihood yields \(D(R_i\Vert P_i)\le C_\epsilon\)
for the law switched to \(m^\delta\) compared with the law continuing
with \(q^\delta\). This bound is independent of \(H\) and of cutoff.
It does not invoke an exchange symmetry of \(q^\delta\).

For completeness the needed common reference mass follows from
Imbert–Silvestre, *The weak Harnack inequality for the Boltzmann
equation without cut-off*, Theorem 1.5, arXiv:1608.07571. The pointwise
two-sided stable bounds give its coercivity, directional lower bound
where required, and both integrated tails; exchange symmetry makes
both cancellation terms (1.6)–(1.7) vanish. For any endpoint
classifier \(0\le g\le1\) with bounded support, the reference
evolution from \(-1\) is a bounded variational solution. The theorem,
on a fixed interior cylinder surrounding the switch, bounds
\[
 |P^m_{-\epsilon,-1}g(z)-P^m_{-\epsilon,-1}g(z')|
                        \le C |z-z'|^\alpha
\]
for almost every pair in a small central phase ball, with uniform
constants for \(0<\epsilon<1/8\). The cylinder may have a fixed upper
time \(0\), and the reference kernel is defined up to this time.
The continuous interior representative agrees at the prescribed switch
time with its \(L^2\)-continuous mild trace almost everywhere in phase
by taking neighboring typical times. Increasing compact cutoff sets and
monotone convergence extend the difference bound to arbitrary
indicator classifiers \(g\). This use of Hölder regularity is restricted
to the exchange-symmetric reference kernel.

Choose the small central ball so that \(C|z-z'|^\alpha\le1/4\)
inside it. Then choose \(\epsilon>0\) sufficiently small that both
original warm-up laws give this ball probability at least \(7/8\).
This follows from the true even maximal bound \(C\epsilon L^{-\sigma}\)
at a fixed small velocity threshold and from the integrated flight;
shrink the starting late cylinder by a further structural factor.
With independent warm draws from the two laws, the contribution of
the complement of this pair event is at most \(1/4\); the expectation
of the absolute difference of classifier expectations is therefore
at most \(1/2\). Both warm distributions have densities. Taking all
classifiers shows common mass at least \(1/2\) for the two switched
endpoint measures. The numbers determining \(\epsilon\) are fixed
before \(C_\epsilon\) in the entropy comparison. The resulting
actual common mass from the binary entropy inequality of WRC29 is
a uniform positive number independent of \(H\).

Finally choose \(H\) small enough to subtract the true exit
probabilities \(C H\), and only then choose the late cylinder radius.
Inside the three-quarters box \(q^g=q\); the common inner cutoff changes
the fixed classical generator by its \(o_\delta(1)\) small-mark error.
All exterior receiving values and any overshoot are evaluated at
their true locations. The rest of WRC29's stopped single-cylinder
argument and the audited NB2 full-tail iteration apply unaltered.
This proves the claim.

The thin exchange-defect criterion uses two different directions of
comparison. The analytic upper and Hölder bounds quoted here apply
to the constructed exchange-symmetric reference; their baseline
symmetry is a stronger condition than increment evenness alone.
The controlled reverse path entropy transfers an endpoint estimate
to the actual row with the specified extra defect restriction.

Sources: [Auscher–Niebel, (1.3)–(1.5), Theorem 1.1](https://arxiv.org/pdf/2610.06214);
[Imbert–Silvestre, (1.3)–(1.7), Theorem 1.5](https://arxiv.org/pdf/1608.07571);
WRC29 v1 955a7ed343a99226d30e4b59a594b14b0d19e28b and review
02b1f43b0d77afe69de363ab926a21b437c9b7c9.
