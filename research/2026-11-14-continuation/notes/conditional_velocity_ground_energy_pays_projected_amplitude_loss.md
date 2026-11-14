# Conditional velocity ground energy pays the projected amplitude loss

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **CVE**, version 1.
Status: proved frozen-prior positive theorem, including literal product
sources; independent audit requested. No bound on a generic evolved
native conditional velocity density is asserted.

FCA disproves the unrestricted fixed-label projected amplitude bound.
The exact missing mixture estimate has a useful positive form: the
stable Dirichlet energy of the square root of the conditional velocity
density pays changes in the hidden spatial mixing weights. The theorem
allows a completely singular spatial marginal and an arbitrary bounded
coefficient depending on both phase variables.

## 1. Statement with all constants and measures visible

Let 0<sigma<2 and let P_a be the isotropic stable semigroup on R^d,
with generator L_0 f=int[f(v+w)-f(v)-the canonical small linear term]
nu(dw), normalized to Fourier multiplier -|xi|^sigma. A constant in
nu is included in the notation. Define the FULL stable root energy

    E_sigma(r)=int_Rd int_Rd
                   |sqrt(r(v+w))-sqrt(r(v))|^2 nu(dw)dv.      (CVE1)

Let the finite positive phase prior have the disintegration

    mu(dx,dv)=m(dx) r_x(v)dv,
    r_x>=0,  int r_x(v)dv=1 for m-almost every x,
    E_bar=int E_sigma(r_x)m(dx)<infinity.                     (CVE2)

The spatial measure m need not have a density. Let c(x,v) be real and
bounded, with B=||c||_infinity. For 0<kappa_0<kappa_1 and H>0, use
the exact projected experiment FCA1:

    p_(h,kappa)=P_(kappa h^(sigma+1))push_h mu,
    q_(h,kappa)=P_(kappa h^(sigma+1))push_h(c mu),
    V(h,kappa)=int q_(h,kappa)^2/p_(h,kappa),
    push_h(x,v)=x+h v.

For every epsilon>0,

    int_0^H [V(h,kappa_0)-V(h,kappa_1)]dh/h
      <=(1+epsilon) log(kappa_1/kappa_0) int c^2 dmu
        +16(1+epsilon^(-1)) B^2
                       (kappa_1-kappa_0)H E_bar.             (CVE3)

The constant is independent of a lower age cutoff, the spatial
geometry, coefficient derivatives, and the number of components in m.
Both terms on the right have explicit scope. In particular no finite
root energy is inferred merely from a posterior small-ball bound.

## 2. Rescale only the output, retaining the hidden spatial mixture

At fixed h, the invertible output scaling y->y/h leaves the quadratic
potential unchanged. Stable scaling changes the noise age to a=kappa h.
For each x put

    r_(x,a)=P_a r_x,
    q_(x,a)=P_a(c(x,.)r_x),
    f_(x,a)=q_(x,a)/r_(x,a),             |f_(x,a)|<=B.

In the scaled output variable y,

    p_(a,h)(y)=int r_(x,a)(y-x/h)m(dx),
    q_(a,h)(y)=int r_(x,a)(y-x/h)f_(x,a)(y-x/h)m(dx),
    u_(a,h)=q_(a,h)/p_(a,h).                              (CVE4)

The shifts x/h remain present throughout. They are neither frozen
across h nor discarded. At each fixed h, all components evolve by
the SAME stable convolution in the amplitude parameter a.

For positive amplitude, the exact quadratic perspective identity is

    -partial_a int q_(a,h)^2/p_(a,h)=D_mix(a,h),
    D_mix(a,h)=int p_(a,h)(y)
                         int |u_(a,h)(y+w)-u_(a,h)(y)|^2 nu(dw)dy.
                                                                  (CVE5)

The same identity before mixing x gives

    J_sep(a)=int m(dx) int r_(x,a)(v) f_(x,a)(v)^2dv,
    -J_sep'(a)=D_sep(a)
       :=int m(dx) int r_(x,a)(v)
                                int |f_(x,a)(v+w)-f_(x,a)(v)|^2nu(dw)dv.
                                                                  (CVE6)

There is no factor two missing: with Gamma(f)=int(Delta_w f)^2nu,
the derivative of the quadratic perspective is -int p Gamma(u).
For finite regularizations these formulas follow by the full nonlocal
product identity and integration. For general finite inputs they are
the corresponding integrated nonnegative stable-semigroup dissipation
identities, obtained by positive-amplitude regularization and monotone
interval exhaustion. All large marks remain.

## 3. Exact mixture estimate via the square roots of the grounds

Fix a,h,y,w. Write v_x=y-x/h, and let lambda and lambda' be the
posterior distributions of the hidden x at outputs y and y+w:

    lambda(dx)=r_(x,a)(v_x)m(dx)/p(y),
    lambda'(dx)=r_(x,a)(v_x+w)m(dx)/p(y+w).

Then the posterior increment splits exactly as

    u(y+w)-u(y)=A+B_0,
    A=int [f_(x,a)(v_x+w)-f_(x,a)(v_x)]lambda'(dx),
    B_0=int f_(x,a)(v_x)[lambda'-lambda](dx).              (CVE7)

Conditional Jensen gives

    p(y+w)|A|^2
       <=int r_(x,a)(v_x+w)|f_(x,a)(v_x+w)-f_(x,a)(v_x)|^2m(dx).
                                                                  (CVE8)

The second term is the genuine change in mixture weights. It cannot
be set to zero. The Hellinger estimate gives

    |B_0|^2<=4B^2 int |sqrt(dlambda')-sqrt(dlambda)|^2.

For vectors a(x)=sqrt(r_(x,a)(v_x+w)) and
b(x)=sqrt(r_(x,a)(v_x)) in L2(m), their norms are sqrt(p(y+w)) and
sqrt(p(y)). The triangle and reverse triangle inequalities imply

    ||a-(||a||/||b||)b||_2<=2||a-b||_2.

Multiplying the preceding Hellinger estimate by p(y+w) therefore yields

    p(y+w)|B_0|^2
       <=16B^2 int |sqrt(r_(x,a)(v_x+w))-sqrt(r_(x,a)(v_x))|^2m(dx).
                                                                  (CVE9)

Zero-density cases follow by the same inequality by a positive
regularization; at a>0 each nonzero probability component is already
strictly positive. The normalization of the posterior has been
accounted for in the vector inequality, rather than treated as fixed.

Apply weighted Young to CVE7, integrate y,w, and use the symmetry of
nu to write the total dissipation with weight p(y+w) instead of p(y).
Translations by x/h disappear only at this legitimate integration
step. Equations CVE8--9 give

    D_mix(a,h)<=(1+epsilon)D_sep(a)
        +16(1+epsilon^(-1))B^2 int E_sigma(r_(x,a))m(dx).    (CVE10)

This is the required positive mixture bound. In particular the hidden
label denominator does not disappear; its cost is the displayed root
energy term.

## 4. Stable convolution contracts the ground root energy

For every shift w, Jensen/Cauchy--Schwarz for the same positive
convolution gives

    ||sqrt(P_a r(.+w))-sqrt(P_a r)||_2^2
                         <=||sqrt(r(.+w))-sqrt(r)||_2^2.    (CVE11)

Indeed sqrt(P_a f P_a g)>=P_a sqrt(fg), and integrating this inequality
pays the two unit masses and their Hellinger affinity. Integrating
CVE11 against the FULL nu(dw) proves

    E_sigma(P_a r)<=E_sigma(r).                            (CVE12)

Thus the last term in CVE10 is at most the same constant times E_bar,
uniformly in a and h. No bound on a derivative of r_x in x is used.

## 5. The amplitude rectangle now telescopes

At each fixed h, CVE5 and CVE10 give

    V(h,kappa_0)-V(h,kappa_1)
       <=(1+epsilon)int_(kappa_0 h)^(kappa_1 h)D_sep(a)da
          +16(1+epsilon^(-1))B^2(kappa_1-kappa_0)h E_bar.   (CVE13)

The first term is a one-parameter stable-channel work independent
of the spatial shifts. By nonnegative Fubini,

    int_0^H dh/h int_(kappa_0 h)^(kappa_1 h)D_sep(a)da
       <=log(kappa_1/kappa_0)int_0^(kappa_1 H)D_sep(a)da
       <=log(kappa_1/kappa_0)int c^2 dmu.                  (CVE14)

The last inequality uses J_sep(a)<=int c^2dmu by conditional Jensen
and the nonnegative dissipation identity. Integrating the second term
of CVE13 against dh/h gives exactly its factor H. This proves CVE3.

## 6. Native product faces and the precise evolved-law limitation

For a fixed Student receiver r(v)=C<v>^(-d-sigma), or its normalized
native product ground eta proportional to r(v)^2, the root energy
E_sigma(r) is finite. For |w|<=1 the translation estimate is bounded
by |w|^2||grad sqrt(r)||_2^2; for |w|>1 it is at most four times the
mass, and the stable large-mark measure is finite. Hence a literal
product source m(dx)r(v)dv satisfies CVE3 structurally, for every
bounded label c(x,v), even when its spatial measure is singular.

The same applies to any prior satisfying the explicit conditional
root-energy premise CVE2. It does NOT apply automatically to an
arbitrary positive-age actual law: the conditional distribution of
V given X may fail to have this density or a structural root-energy
bound. KLP/SPV posterior spread concerns a noisy spatial observation;
it is not CVE2. The RLO/MCE obstruction to a different mixed carrier
likewise must not be silently identified with CVE2.

FCA's priors have narrow smooth velocity bumps independent of X, so
they formally satisfy CVE2 for each finite N, but their root energy
grows at least at the corresponding inverse stable smoothing scale.
Thus CVE3 is consistent with FCA's unbounded sequence. The useful
distinction is quantitative conditional ground energy, not merely
smoothness of each individual prior.

This theorem supplies a rigorous amplitude budget on genuine product
birth faces. To use it after actual kinetic evolution, one must pay
the physical current or establish the conditional root-energy term
in the correct native chronology. No unchanged coefficient radius,
new mixed density, or target resolution is inferred here.

The projected-amplitude question was proposed by /root. This mixture
calculation was developed after the FCA counterconstruction, keeping
its hidden-denominator failure explicit. It uses only the stated
stable-semigroup identities and the elementary Hellinger contraction;
its source-free and source-face scopes are deliberately separated.
