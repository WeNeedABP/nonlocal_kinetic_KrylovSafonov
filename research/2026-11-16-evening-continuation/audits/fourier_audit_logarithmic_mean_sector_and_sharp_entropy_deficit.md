# Independent audit of the logarithmic-mean sector and single-shear deficit

Date: 2026-11-16 UTC. Auditor: /root/fourier_contrast.
Source: ../notes/root_logarithmic_mean_sector_bound_and_sharp_entropy_deficit.md
Frozen source blob: ff8d8aeeb3a213ad867723ceca5bd76efe4135ec (LMS26 v1).

Verdict: **NO_GAP_FOUND in the stated auxiliary actual-law theorem and
the universal pair-ratio sharpness claim.** This verdict does not prove
the classical target, a density theorem, native overlap, or the optimal
dimension of an actual kinetic law. The source itself preserves those
scope restrictions. The separate FCD dimension corollary remains bound
to its own review status.

The source was read in full. The load-bearing pair estimate, reflection,
signed effective row, kernel entropy identity, regularization, and
characteristic constants were reconstructed below. No numerical test
is needed for these explicit analytic identities.

## A1. The complete latent pair and all numerical constants

For j,j'>0 on a probability space, put

    rho=E j, rho'=E j', L=log(rho'/rho),
    D=(rho'-rho)L,
    D_J=E[(j'-j)log(j'/j)].

The logarithmic mean admits

    ell(u,v)=int_0^1 u^(1-a)v^a da.

For 0<a<1 the quadratic form of the Hessian of its integrand is

    -a(1-a)u^(1-a)v^a (du/u-dv/v)^2,

so each integrand and therefore ell are jointly concave. Jensen gives
E ell(j,j')<=ell(rho,rho'). This is valid also for a finite latent measure:
normalize its mass and use one-homogeneity; the normalization cancels.

If |a-m|<=r with m>0, weighted Cauchy--Schwarz gives

    |E[(a-m)(j'-j)]|^2
       <=r^2 E[(j'-j)^2/ell(j,j')] E ell(j,j')
       <=r^2 D_J ell(rho,rho').

Multiplying by L^2 yields

    |J_a-mD|<=r sqrt(D D_J),       J_a=E[a(j'-j)]L.     (A1)

At rho=rho' both D and J_a are zero, so no division by a zero
logarithmic difference occurs. Infinite joint production makes the
one-sided extended inequality harmless; the later kernel integration
is finite.

For x=sqrt(D), A1 is the quadratic m x^2-r x sqrt(D_J).
Its unconstrained minimum over x>=0 is -r^2 D_J/(4m).
Retaining mD/2 before minimizing gives instead

    J_a>=(m/2)D-r^2 D_J/(2m).                           (A2)

With q in [lambda,Lambda], m=S/2 and r=R/2, A2 becomes

    J_q >= (S/4)D - R^2/(4S) D_J
          = c(D-theta D_J),

where c=S/4 and theta=R^2/S^2. These are exactly LMS9--11.
No lower bound on a itself was used; only m>0 was needed.

A useful additional domination for the later signed-chain passage
follows from the same calculation. The log-sum inequality gives
D<=D_J. Hence

    |J_a|<=(|m|+r)D_J.                                  (A3)

Thus the physical signed pair integrand is absolutely controlled by
the complete joint kernel production. The proof never needs to treat
a signed separated coefficient as a positive Markov generator.

## A2. The asserted ratio is sharp at the pair interface

For lambda<Lambda the displayed latent probabilities are positive and
sum to one. With j=1 and j'=1+/-epsilon S/R they are strictly positive
when 0<epsilon<R/S. Direct calculation gives

    rho'=1+epsilon,
    E[q(j'-j)]= (lambda Lambda/S)(epsilon S/R)
                  -(lambda Lambda/S)(epsilon S/R)=0.

Taylor expansion of log(1+x), at these fixed two weights, gives

    D=epsilon^2+O(epsilon^3),
    D_J=epsilon^2 S^2/R^2+O(epsilon^3).

Therefore any inequality J_q>=A D-B D_J with fixed A>0 implies
B/A>=R^2/S^2 on sending epsilon to zero. LMS11 attains that ratio.
The limiting example does not assert equality of a dynamic entropy
bound or provide a kinetic counterexample.

The stated smoothing-posterior realization is also valid. For a fixed
strictly positive continuous integrable density K and two distinct
output points, its shifted likelihood ratio cannot be everywhere
strictly on only one side of one: the two translates have the same
integral, and equality everywhere would force nontrivial translation
periodicity of an integrable density. Values on both sides of one can
be joined by a fixed compact segment. Continuity supplies the ratios
1+/-epsilon S/R for all small epsilon. Choose prior masses proportional
to the prescribed first-output posterior masses divided by the two
positive kernel values. The common normalization scales J,D,D_J by
the same factor and leaves their ratio unchanged. Two distinct prior
locations admit a smooth scalar coefficient attaining lambda and
Lambda there. Its derivatives need not be uniform as epsilon shrinks;
no such uniformity is claimed.

## A3. Single-shear kernel geometry and the exact endpoint cost

The noise directions are D_r w=(-r w,w), 0<=r<=h. One common stable
subordination produces a Gaussian covariance

    Cov = constant int_0^h D_r D_r^T dS_r,

conditional on a positive sigma/2-stable clock S. On two separated
subintervals, e.g. [0,h/4] and [3h/4,h], the clock masses are strictly
positive almost surely. For any one direction from each interval the
two associated rank-d maps span the phase space, uniformly on a
compact positive h interval. Hence Cov is bounded below by a fixed
multiple of the smaller of those two masses. It is bounded above
by a constant times the total clock mass.

Negative moments of each positive stable clock mass are finite to
every order, as follows by integrating its Laplace transform against
a power. Positive moments below sigma/2 are finite. Conditional
Gaussian derivative estimates and Holder therefore give all the
stated bounded derivatives and weighted L1 derivative norms for
weights |z|^gamma, gamma<sigma. This reconstructs the needed FRA6
argument for ONE direction interval. A second slope family is not
needed for nondegeneracy.

The exact kinetic dilation is

    K_h(x,v)=h^(-Q)K_1(x/h^(1+1/sigma),v/h^(1/sigma)),
    Q=d(1+2/sigma).

Now R_h(x,v)=(-x-hv,v) is an involution with absolute determinant one.
It sends D_r w to D_(h-r)w. Since the Levy exponent averages the
directions with constant weight c dr, changing r to h-r preserves
the law. Thus K_h(R_h z)=K_h(z), not merely a comparison up to constants.
Changing the base variable in the nonnegative entropy dissipation gives

    D_0(K_h)=D_(D_h)(K_h).                               (A4)

The exact auxiliary equation is partial_h K_h=c L_(D_h)K_h.
Its entropy chain and scaling yield

    c D_(D_h)(K_h)=Q/h,
    D_0(K_h)=Q/(c h).                                   (A5)

The source's positive-height convexity argument, checked in A5 below,
makes these identities equalities. Dilation first makes the relevant
dissipation a constant times 1/h, so equality at almost every h
upgrades to all h>0. This does not compare endpoint and oblique
dissipation of an arbitrary output rho. The reflection is a property
of the fixed kernel K_h alone.

## A4. Exact commutator and the legitimate signed subtraction

In Fourier variables the kinetic transport is -xi.partial_eta.
For the smoothing exponent Q_h=c int_0^h |eta-r xi|^sigma dr,

    xi.partial_eta Q_h
       =c(|eta|^sigma-|eta-hxi|^sigma).

Thus the transport commutator equals c(L_(D_h)-L_0)P_h.
Convolving the actual full mark numerators, with the original history
frozen as latent variable, gives exactly

    T rho=L*_(A-c)rho+c L_(D_h)rho,
    A=E[q_t(w)K_h(z-Z_t)]/rho.

The actual mark evenness passes to A and permits the symmetric paired
entropy formula. No exchange symmetry between different source states
is assumed.

The latent coefficient in the first term is q-c. Its midpoint is c
and its distance from that midpoint is at most R/2. It may be negative.
A1--A2 are scalar algebra for precisely this real bounded label;
positivity of A-c is not used.

Applying the completed-square bound LMS9 and integrating its complete
joint production gives

    partial_t E+c D_(D_h)(rho)
       <=R^2/(16c) D_0(K_h)
       =R^2/(16c^2) Q/h
       =theta Q/h.

The same auxiliary flow gives partial_h E=-c D_(D_h)(rho). Therefore

    (partial_t-partial_h)E<=theta Q/h.

All factors one half in the paired definitions are common and cancel
exactly as above. The source's constants are correct.

One can also check why c=S/4 is natural. For a general subtraction
c' in (0,S/2), the completed-square/reflection calculation gives the
coefficient R^2/[16 c'(S/2-c')]. Its minimum is attained at c'=S/4,
where it equals R^2/S^2. This is an optimization inside the displayed
single-shear entropy argument, not a claim that no other dynamic
argument can do better.

## A5. Positive-height weak chains and every logarithmic boundary

The assumed initial beta moment and the actual full-row maximal
estimate give bounded beta moments of the phase path on the fixed
physical horizon. Use 0<gamma<beta to retain spare moment tails.
The weighted kernel derivatives established in A3 make every
centered stable second difference and the combined transport
commutator weighted L1 on compact positive auxiliary intervals.
This avoids a separate first velocity moment at sigma<=1.

Add the source's disjoint static latent copy delta g dz with original
coefficient lambda. Its observation is delta P_hg, not delta g.
The augmented observation has mass 1+delta and the SAME auxiliary
evolution. Concavity/homogeneity in A1 remains valid at that mass;
the complete joint kernel production is exactly
(1+delta)D_0(K_h).

The actual weak forward equation for the added static prior has error

    delta P_h(Tg-L_lambda g).

This follows by applying the same commutator to P_hg. It is the
correct sign and includes the static prior's transport source.
Weighted L1 norms are bounded on every compact positive h interval.
Since gamma<1, translating g by a bounded vector changes it by only
a bounded multiplicative factor. Restricting the kernel convolution
to a bounded noise ball therefore gives P_hg>=C g uniformly on such
an interval. The logarithmic source pairing is consequently
O(delta[1+|log delta|]).

Truncated logarithms now have ordinary chain rules in Galilean
coordinates, and kinetic cutoffs pass with the spare moment. Small
mark truncations use centered second-difference bounds, while the
entire stable large tail is paid by gamma<sigma. No deleted-tail or
unpaid killing term appears.

For the auxiliary identity, the regularized chain and Fatou first
give integrable D(rho) on each compact h interval. The analogous
D(P_hg) is integrable. The pair map

    (u,v)->(u-v)(log u-log v)

is jointly convex, nonnegative and one-homogeneous (it is the sum of
two relative-entropy perspectives). Thus it is subadditive and

    D(rho+delta P_hg)<=D(rho)+delta D(P_hg).

The right side is integrable on the interval. Pointwise convergence
and dominated convergence therefore upgrade the limiting auxiliary
chain to equality. This reconstructs the step required for A5,
rather than relying only on a one-sided Fatou statement.

For the physical signed term, A3 supplies the missing explicit
domination if one wants to pass that term directly: its absolute
integral is bounded by a structural constant times the finite
complete joint kernel production. Alternatively the regularized
one-sided inequality already passes distributionally. Either route
retains the original physical law and all entropy faces.

The bounded positive-height kernel, narrow continuity of the actual
marginals, and spare gamma-moment tails give joint continuity of
E(t,h). These are exactly the continuity hypotheses needed for the
characteristic integration; no extra coefficient regularity is hidden.

## A6. Characteristics, focal projection and quantization

Define the invariant coordinate k=h+t and
F(t,k)=E(t,k-t). Then partial_t F=(partial_t-partial_h)E.
Mollification of the distributional inequality on an interior
rectangle and continuity give

    E(t,h)<=E(s,h+t-s)+theta Q log((h+t-s)/h).

The incoming entropy is bounded above by the kernel supremum at
height h+t-s. This gives exactly LMS3, including delta=1-theta.
The proof works on every compact positive-height range; h+t-s is
not required to remain below one because the kernel is defined for
all positive heights. Positive entropy follows with the moment-paid
negative part.

For the actual focal coordinate Y_s=X_s+(T-s)V_s, integration by
parts gives dY_s=(T-s)dV_s. Stable homogeneity gives the deterministic
activity factor a(s)=(T-s)^sigma, with zero symmetric-truncation
drift. No common projected coefficient between different colors is
assumed.

Applying A2 directly to the ORIGINAL coefficient q yields

    (partial_s-c a(s)partial_h)Ent
                      <=c theta a(s)(d/sigma)/h.

The decreasing characteristic has initial height
h+c T^(1+sigma)/(1+sigma). Integrating its forcing and bounding its
incoming face prove LMS4 with exactly that constant c. The vanishing
terminal activity causes no singular division: the calculation
remains in physical time and passes to T by continuity.

The cell-entropy conversion is the independently checked FCS/UQC
additive-channel argument. Conditional on a spatial or kinetic cell,
the rescaled input remainder lies in a fixed unit cube, so its
additional channel information is uniformly bounded by a moment
reference. The noise entropy has respectively dimension d or kinetic
dimension d(sigma+2) in log(1/r). Hence LMS5--6 have exactly the
coefficient delta=4lambda Lambda/S^2.

For the optional FCD null-set corollary, the source correctly retains
the separate review-status requirement. Its conditional-history use
does not turn a packing-dimension statement into a density or
Hausdorff-dimension assertion.

## A7. Provenance check and limits of this audit

The complete inherited FHB and its audit were read. FHB already
establishes a strict all-contrast integrated phase deficit through
the entire latent-source posterior and a two-oblique small leg.
That theorem is not new here.

The complete FQC,
research/2026-11-04-window/regularization_entropy_deficit_quantitative_corollaries.md,
blob f4d1c21aaeb6c5331e2e88c9dc69ae0dabbb0846, was also read.
Its explicit deficit is bounded below by a structural multiple of
1/[1+r^(2+2/sigma)], r=(Lambda-lambda)/lambda. It does not contain
the logarithmic-mean sector, the single-shear reflection, or the
explicit ratio 4lambda Lambda/(lambda+Lambda)^2.

Targeted local path/content searches and GitHub default-branch searches
for logarithmic mean, Kantorovich, and kernel reflection returned
no matching older derivation among the inspected excerpts. The
Kantorovich results concern finite contact/coupling duality, not this
sector comparison. Search is not an exhaustive proof of novelty.
Relative to the fully inspected FHB/FQC inputs, LMS's sharp pair
ratio and one-kernel reflection are substantive improvements.

This audit does not certify a generic actual spatial density.
STC's singular terminal law and RLO's singular velocity occupation
remain compatible with the logarithmic bounds. Nor does it certify
a common native color row after focal projection. The unresolved
classical target still requires an actual communication/overlap or
another valid regularity mechanism.
