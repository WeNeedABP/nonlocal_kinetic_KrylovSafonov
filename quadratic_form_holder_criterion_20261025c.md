# A coercive quadratic form suffices without an Hs sector bound

Date: 2026-10-25. Author: `/root/radial_physical_entropy`.
Status: complete proper-subclass criterion using the independently audited
OSD4--7 analytic argument; independent review of this extension requested.

This strengthens the one-sided-defect theorem by allowing a distributional
positive transpose defect that is small relative to the collision energy.
No decomposition of that defect into positive and negative measures is
required. The argument retains a positive quadratic form until Cauchy--Schwarz
can be applied to it; bounding the raw defect in absolute value would lose it.

## QFH1. Additional hypothesis and conclusion

Use the global extension and stable bounds in OSD1, and let

    Gamma_K(f,g)=integral dv integral dw
              [f(v+w)-f(v)][g(v+w)-g(v)]K(t,x,v,w),
    D=L*1,   <D,eta>=integral L eta(v)dv.

Suppose that for fixed theta in (0,1] and M>=0, uniformly for almost
every (t,x),

    <D,phi^2> <= (1-theta)Gamma_K(phi,phi)+M||phi||_2^2
                     for all real phi in C_c^infinity. (QFH1.1)

Then the exact target-shaped interior Holder estimate holds, with constants
depending additionally on theta,M. Equivalently, the hypothesis is the
uniform Garding inequality

    -integral (Lphi)phi
         >=(theta/2)Gamma_K(phi,phi)-(M/2)||phi||_2^2.   (QFH1.2)

The equivalence follows from L(phi^2)=2phi Lphi+Gamma(phi).
Neither condition is supplied by the unrestricted target assumptions.
There is no assumption that L maps Hs to H^(-s), and no such assertion
is made in this note.

## QFH2. A positive form controls the signed defect in a weaker dual space

Define, initially on compact smooth real functions,

    B(f,g)=(1-theta)Gamma_K(f,g)+M integral fg-<D,fg>.

This is a symmetric positive semidefinite bilinear form by QFH1.1.
Consequently

    |B(f,g)|^2<=B(f,f)B(g,g).                         (QFH2.1)

For example, this follows by applying positivity to f+t g and minimizing
the resulting quadratic in real t; the zero-diagonal cases follow directly.
The form may have a nontrivial null space, which causes no difficulty.

The outgoing second-increment bound gives the following uniform estimate:

    |<D,phi^2>|<=integral |L(phi^2)|
                          <=C Lambda||phi||_(H_v^2)^2. (QFH2.2)

For |w|<=1 use
||delta_w^2(phi^2)||_1<=|w|^2||D_v^2(phi^2)||_1;
the product rule and Cauchy--Schwarz bound the last norm by C||phi||H2^2.
For |w|>1 use 4||phi||_2^2. The two stable integrals are finite because
sigma<2. This proves QFH2.2 without differentiating K.
The upper stable bound for Gamma_K then implies

    0<=B(phi,phi)<=C_(Lambda,M)||phi||_(H_v^2)^2.        (QFH2.3)

Combining these facts with the exact signed jump product identity gives

    <LG,phi>
       =-integral G Lphi-theta Gamma_K(G,phi)
                              +M integral Gphi-B(G,phi). (QFH2.4)

Thus

    ||LG||_(H_v^(-2))
       <=C[||G||_2+Gamma_K(G,G)^(1/2)+B(G,G)^(1/2)].   (QFH2.5)

The outgoing Lphi term uses DDR3.2; the Gamma term uses its ordinary
Cauchy--Schwarz estimate; the B term uses QFH2.1--3. Formula QFH2.4
keeps the signed defect inside a positive form rather than estimating
an unbounded multiplier. All statements extend to compact classical C2
functions by approximation in C2 on a fixed support; the relevant
outgoing L1 and Gamma integrals converge under those approximations.

## QFH3. Energy of the actual classical truncation

Let G>=0 be one of OSD3/OSD7's compact smooth convex truncations, with
G(a)=0 and (T-L)G<=H0. Multiplication by G and QFH2's definition give

    (1/2)d_t||G||_2^2+(theta/2)Gamma_K(G,G)
                          +(1/2)B(G,G)
       <=integral H0 G+(M/2)||G||_2^2.

After integration in x and Gronwall,

    sup_t||G(t)||_2^2+||G||_(L2 H_v^s)^2
                         +integral dt dx B(G,G)
       <=C_(theta,M)||H0||_2^2.                       (QFH3.1)

The stable lower bound converts theta Gamma_K into the velocity Hs
seminorm. QFH2.5 consequently yields

    ||LG||_(L2_(t,x)H_v^(-2))<=C_(theta,M)||H0||_2.     (QFH3.2)

For each fixed smooth compact truncation the nonnegative defect
nu=LG+H0-TG, with its terminal zero-extension atom, is a finite measure.
Finiteness follows directly from the outgoing L1 bound for LG, compact
support and classical derivatives; its numerical mass need not be
uniform in the smoothing parameter. The subsequent estimates use only
QFH3.1--2, not that mass. This avoids requiring a signed-measure
interpretation of D.

## QFH4. Positive envelope and target-shaped conclusion

Apply OSD4--6 to

    A=LG-Delta_v G+G+H0,
    g=(T-Delta_v+1)^(-1)A.

The Fourier-Schur estimate gives ||g||_2<=C||A||_(L2 H_v^(-2)).
Since PG=A-nu with nu>=0, its positive causal inverse gives g>=G>=0.
Also Tg belongs to L2 H_v^(-2). Full spacetime velocity averaging and
the positive-mollifier level-set argument therefore give

    ||G||_Lp^2<=C_(theta,M)||H0||_2^2

for some structural p>2. This is uniform for the smooth convex
approximations of the original positive part. Fatou gives the same local
gain for that truncation, exactly as in OSD7.

The first De Giorgi recurrence and the audited BAH barrier/propagation
chain now apply. Under kinetic rescaling, theta is unchanged and M
becomes r^sigma M; the compact-cylinder/essential-norm/Euclidean-Holder
interface is the same as OSD7. This proves QFH1. The OSD dependency was
reviewed unchanged at source blob 54cf370b2fc16e22606dcc928a4dc638ecd07393;
its separate audit is `one_sided_defect_holder_audit_20261025c.md`.

## QFH5. Relation to the full-class bottleneck

The case D<=M is QFH1.1 with theta=1, so QFH includes OSD. A signed
measure D=D_+-D_- with form-small D_+ is another sufficient instance,
but the formulation does not require D itself to be a measure.

The exact full target has no uniform Garding premise of the form QFH1.2.
There is a short direct test even inside the already solved scalar class.
In d=1 fix a0>epsilon>0 and set

    L_n=(a0+epsilon cos(nv))L_0,
    L_0 f=integral [f(v+w)-f(v)]|w|^(-1-sigma)dw.

The integral has its symmetric principal-value convention. These kernels
all have the same strict ellipticity tuple. Choose a nonzero compact
smooth real chi and b=epsilon/(2a0), and put

    f_n=chi(v)(1-b cos(nv)).

If c_sigma=integral(1-cos w)|w|^(-1-sigma)dw>0, the Fourier multiplier
of L_0 is -c_sigma|xi|^sigma. Dominated convergence in Fourier space gives

    n^(-sigma)L_0[chi exp(i n v)]
                         +c_sigma chi exp(i n v) ->0 in L2.

For example, after shifting the Fourier variable the multiplier ratio
|n+xi|^sigma/n^sigma tends to one and is bounded by C(1+|xi|^sigma),
which is square-integrable against the Schwartz transform of chi.
The low-frequency L_0 chi term vanishes after this normalization.
Riemann--Lebesgue averaging of cos(nv), cos^2(nv), and cos^3(nv) then gives

    n^(-sigma)[-integral f_n L_n f_n]
       -> (c_sigma/2)(a0 b^2-epsilon b) integral chi^2
       =-c_sigma epsilon^2/(8a0) integral chi^2 <0.      (QFH5.1)

Yet ||f_n||_2 stays bounded. Thus even a uniform lower bound
-integral f_n L_n f_n>=-M||f_n||_2^2 fails for this fixed ellipticity
tuple. In particular QFH1.2 is not automatic, however small the fixed
positive contrast epsilon/a0 is.

This is not a Holder counterexample. These scalar kernels are covered
by baseline AH; moreover q_n=(a0+epsilon)/(a0+epsilon cos(nv)) is a
uniformly bounded fixed dual reference for every jump cutoff, so DDR
also applies. The example distinguishes weighted cancellation from
unweighted coercivity, and keeps the QFH criterion in its exact scope.
