# An adapted Gaussian auxiliary flow for every stable order

Version AGF1, 2026-10-24. Written auxiliary candidate; self-checked,
separate review pending. The full-class statement below is conditional
on a signed mixed-flux bound. The unconditional absolute-flux statements
retain the specified position-independent or prescribed-focus structure.
No unrestricted target resolution is claimed.

Dependencies: the collision/entropy pairing SVE1--SVE3 in
`smooth_velocity_entropy.md`; the weighted all-order spatial derivative
theorem ASD1--ASD5 in `all_sigma_spatial_derivatives.md`, frozen
`142055b8bfbcb107983a4732a2078b671237db32`, with separate audit
`35aff91fce8c621a37e694374e3d570f3cb04874`; the exact closed-coordinate
and packing calculations CFS3 and FFC2--FFC4. The changed Gaussian
matrices and all changed exponents are proved here.

## AGF1 — Positive Gaussian flow and exact operator signs

Fix d=1, 0<sigma<2, and choose

    0<theta<min(1,2sigma).

Set

    A=1,
    B=theta/(theta+1)^2,
    C=B/[2(theta+2)],
    D=theta+(theta+2)^2/theta,

and define the probability Gaussian S_h by Fourier multiplier

    exp[-Phi_h(xi,eta)],
    Phi_h=h^theta eta^2-B h^(theta+1)eta xi
                              +C h^(theta+2)xi^2.       (AGF1.1)

Our Fourier convention sends partial_x and partial_v to i xi and i eta.
The covariance of S_h is twice the matrix of this positive quadratic
form:

    Sigma_h=2[[C h^(theta+2),-B h^(theta+1)/2],
              [-B h^(theta+1)/2,h^theta]].

Its determinant is a positive structural constant times h^(2theta+2).
Indeed C-B^2/4=theta(theta^2+2theta+2)/
[4(theta+2)(theta+1)^4]>0. The conditional vertical variance is

    2(1-B^2/(4C))h^theta
       =[1+(theta+1)^(-2)]h^theta.                    (AGF1.2)

Consequently ||S_h||_(1->infinity)<=C_theta h^(-theta-1), and Gaussian
Fisher contraction gives sqrt(F_v(S_h mu))<=C_theta h^(-theta/2) and
sqrt(F_x(S_h mu))<=C_theta h^(-(theta+2)/2) for every probability mu.

Let mathcal B_h be the diffusion operator whose nonnegative quadratic
symbol is partial_h Phi_h, meaning its Fourier multiplier is minus that
quadratic form. Thus partial_h S_h=mathcal B_h S_h. Its diffusion matrix,
in coordinate order (x,v), is

    [[(theta+2)C h^(theta+1),-(theta+1)B h^theta/2],
     [-(theta+1)B h^theta/2,theta h^(theta-1)]].

It is positive definite. Its vertical Schur complement is exactly
(theta/2)h^(theta-1). Define the second diffusion operator mathcal M_h
by matrix

    [[B h^(theta+1),-h^theta],
     [-h^theta,D h^(theta-1)]].

The matrix of mathcal M_h-mathcal B_h has, after the natural diagonal
scaling, entries

    [[B/2,-(theta+2)/(2(theta+1))],
     [-(theta+2)/(2(theta+1)),D-theta]].

Its diagonal entries and determinant are positive; the determinant is
(theta+2)^2/[4(theta+1)^2]. In particular

    0<mathcal B_h<=mathcal M_h                         (AGF1.3)

in the quadratic-form sense of their diffusion matrices.

For T=partial_t+v partial_x, Fourier differentiation gives

    T(S_h f)=S_h(Tf)
       +(mathcal M_h-D h^(theta-1)partial_vv)S_h f.     (AGF1.4)

Indeed the multiplier of the commutator is
xi partial_eta Phi_h=2h^theta eta xi-B h^(theta+1)xi^2,
exactly the multiplier on the right. This specifies the signs without
identifying a positive quadratic symbol with a positive Fourier
multiplier.

## AGF2 — The full radial entropy rectangle remains conditional

For an arbitrary full radial even stable-comparable kernel, take the
actual finite-cutoff measure equation and finite signed stopping/source
convention of SVE3. Put p_h=S_h J_4 mu and R_v=(1-partial_vv)^(-1).
Since |j_4'|,|j_4''|<=j_4, one still has

    |(p_h)_v|, |(p_h)_vv|<=p_h,
    integral |(p_h)_v|^2/(1+p_h)<=mu mass.

The original collision pairing with log(1+p_h) is bounded in absolute
value by C_(sigma,Lambda,theta)(1+|log h|), exactly as in SVE2: the
small-jump second differences are bounded and the large-jump test
supremum now grows at most log(1+C_theta h^(-theta-1)). The same bound
multiplied by the source total variation pays the finite signed source,
including time atoms, by the bounded-derivative chain rule of SVE3.

The only new negative Gaussian cost is

    D h^(theta-1) integral |(p_h)_v|^2/(1+p_h).

Its h integral is at most D/theta times the mass bound. Thus it is
finite for every theta>0; no derivative of the original kernel is used.
The fixed J_4 commutator is still -4 partial_x partial_v R_v p_h.
Using AGF1.3 and partial_h H(p_h)=-E_(mathcal B_h)(p_h), the SVE3
rectangle calculation therefore gives

    integral_0^T H(p_epsilon(t))dt
      <=C_(sigma,Lambda,theta)(1+T+||source||_TV)
        +4 integral_0^T integral_epsilon^1 integral
             partial_v R_v p_h partial_x log(1+p_h) dz dh dt,    (AGF2.1)

where H(p)=integral(1+p)log(1+p). Initial and unit-auxiliary-scale
entropy costs are finite by the Gaussian density bound and the
integrability of |log h|. All measures, initial traces and stopping
conventions are exactly those of the cited SVE3 identity.

For a general admissible x-dependent kernel the signed last term is
still unestimated. Changing theta does not itself supply a full-class
flux bound. In particular AGF2.1 is a conditional interface, not the
requested Holder theorem.

## AGF3 — Actual absolute flux for position-independent laws, all orders

Let mu_t be any un-killed position-independent actual law in ASD1, now
with any 0<sigma<2. Let J be an independent mean-zero velocity label
with variance m, and set p_h=S_h J_v mu_t and
q_h=p_h E[eta | observed state]. ASD1.1 with j=3 and the nonnegative
Fisher interpolation lemma yield

    sqrt(F_x(p_h(t)))
       <=C min(t^(-1-1/sigma),h^(-(theta+2)/2)).         (AGF3.1)

This uses no velocity Fisher information of the actual law. Integration
in physical time gives C h^(-B_theta), where

    B_theta=(theta+2)/[2(sigma+1)]<1.

Therefore

    integral_0^infinity integral_0^1 sqrt(F_x(p_h(t))) dh dt<=C.

Conditional Jensen gives integral q_h^2/p_h<=m. Cauchy--Schwarz then
proves

    integral_0^infinity integral_0^1 integral
        |q_h partial_x p_h|/p_h dz dh dt<=C sqrt(m),     (AGF3.2)

and the same bound holds with denominator 1+p_h. For J=J_4 this is an
absolute bound on the mixed term in AGF2.1, for these un-killed laws.

## AGF4 — One prescribed focus and countable packed focus pieces

Take the actual closed-focus coefficient k_delta of CFO3. At any
endpoint t distinct from its focus, CFS3's normalized closed coordinate
and the weighted ASD theorem give

    ||D_r^3 mu_t||_TV<=C ell^(-3(1+1/sigma)),
    D_r=partial_x-r^(-1)partial_v,
    r=T_*-t,  ell=(1/2)min(t-s,|r|).

This is now valid for every sigma>0. It follows from the weighted
all-order theorem rather than from an unasserted extension of the
earlier sigma>1 proof. The determinant-one coordinate map, convolution
commutation and Fisher interpolation are otherwise unchanged. Hence

    sqrt(F_x(p_h(t)))
       <=C min(h^(-(theta+2)/2),
                 ell^(-1-1/sigma)+h^(-theta/2)/|r|).    (AGF4.1)

On a physical interval of length L<=1, the first term integrates in t
to at most

    C min(L h^(-(theta+2)/2),h^(-B_theta)).

Its h integral is at most C L^(gamma_theta), with

    gamma_theta=(2sigma-theta)/[sigma(theta+2)]>0.       (AGF4.2)

This follows by splitting at
h_0=L^[2(sigma+1)/((theta+2)sigma)]. The coordinate term in AGF4.1 has
the two time-integral bounds L h^(-(theta+2)/2) for h>=L and
C h^(-theta/2)(1+log(L/h)) for h<L. Its h integral is at most
C L^(1-theta/2). Since theta<1 and sigma<2,

    gamma_theta<1-theta/2;

indeed the difference is theta(2-theta sigma)/[2sigma(theta+2)]>0.
Thus it is also bounded by C L^(gamma_theta). The single-focus Fisher
and continuous-label absolute-flux budgets are consequently

    integral_I integral_0^1 sqrt(F_x(p_h(t))) dh dt
       <=C |I|^(gamma_theta),
    integral_I integral_0^1 integral
       |q_h partial_x p_h|/p_h dz dh dt
       <=C sqrt(m)|I|^(gamma_theta),                  (AGF4.3)

with the analogous denominator 1+p_h, uniformly in every real focus.

For countably many prescribed closed-focus pieces, FFC2's single global
finite-cutoff process and deterministic-interval conditioning apply
unchanged. The right sides become C sum_j|I intersect I_j|^(gamma_theta)
and C sqrt(m) times that sum. Under the packing condition

    sum_j|I intersect I_j|^(gamma_theta)
       <=A|I|^(gamma_theta),                          (AGF4.4)

one gets the corresponding uniform bounds with factor A. Geometric
partitions, time reflection with velocity reversal, and kinetic
Galilean scaling have exactly the FFC3--FFC4 interfaces, with the
displayed new exponent. The whole construction still uses one global
cutoff process; accumulation points do not create a new existence
assumption.

## AGF5 — What this extension establishes and what it does not

For every stable order one may choose, for example,
theta=min(sigma,1/2). The adapted auxiliary Gaussian then makes the
actual absolute continuous-label flux integrable in the stated
position-independent and packed-focus classes. The earlier sigma>1/2
restriction was a consequence of a particular Gaussian covariance
scaling, not a limitation of these actual-law benchmarks.

The lower ellipticity bound enters through the closed-coordinate
Fourier derivative theorem. There is still no such theorem for an
arbitrary coefficient depending independently on x and v. AGF2 records
the precise conditional full-class rectangle, while AGF3--AGF4 prove
the flux only for their proper subclasses. No nonlinear Fisher or flux
estimate is transferred to killed laws merely by measure domination,
and no unrestricted Holder conclusion follows here.
