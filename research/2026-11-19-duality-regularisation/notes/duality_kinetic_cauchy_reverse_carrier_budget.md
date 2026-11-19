# A kinetic Cauchy observer repairs the auxiliary reverse-carrier budget

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: auxiliary theorem candidate; independent audit requested. The
same-sign kinetic Cauchy construction and its physical-plus-auxiliary
cancellation were suggested by `/root`. This note proves a self-contained
polynomial lower bound, the resulting ALL-PRIOR reverse entropy estimate,
and the Gaussian reverse-Fisher budget. It does not infer physical
coefficient coercivity, a signed-source bound, or the target theorem.

The precise Gaussian-only obstruction is
`duality_relative_fisher_carrier_obstruction.md`, blob
`669138f08cfec423d9d9f3421389d2abe2863165` (GC), with its independent
audit. The reverse entropy convention is the audited
`duality_reverse_entropy_and_hellinger_budgets.md`, blob
`5ea83fa94658e76e8bb8a2123300f88f5e41eb94` (RE).

TSA v2, `../../2026-11-09-signed-current/notes/two_slope_stable_auxiliary_flow_and_energy_interface.md`,
blob `8fb435cafe4fab800edaa3892540d08d269b0fa7`, and TAF32,
`../../2026-11-19-morning-continuation/notes/receiving_triangular_stable_auxiliary_flow.md`,
blob `88b7ad126f2be716c60122ff614419979e816454`, were read in full.
They already provide positive stable observer/commutator constructions.
The present additional resource is the reverse-pair entropy bound for a
kinetic order-one tail, preserving a positive Gaussian auxiliary part.
No sharp external stable heat-kernel profile is needed.

## 1. A positive common auxiliary evolution

Use the Cauchy normalization

    nu_1(dw)=c_d |w|^(-d-1)dw,
    int (1-cos(eta.w)) nu_1(dw)=|eta|.

For s>=0 set D_s w=(s w,w), and let L_s be the symmetric phase
generator with Levy measure (D_s)_*nu_1. Thus its Fourier symbol is
`-|eta+s xi|`. Fix a>=1. Define a probability convolution K_h by

    Khat_h(xi,eta)=exp[-F_h(xi,eta)],
    F_h=int_0^h s^(a-1)|eta+s xi|ds.                 (C1)

The exponent is a positive mixture of Levy exponents. Since these
constant-coefficient convolutions commute,

    partial_h K_h=h^(a-1)L_h K_h.                    (C2)

Let Q(h) be any differentiable increasing positive covariance family,
with B(h)=Q'(h)/2>=0, and set

    S_h=G_(Q(h))*K_h,
    f_h=S_h*mu, g_h=J_m *_v f_h,                     (C3)

where mu is ANY finite nonnegative phase measure of mass M. The fixed
Bessel observation J_m has shape 0<b<1 and covariance b/m times the
velocity identity. No moment of mu is assumed. Both f and g obey

    partial_h u=div(B(h)grad u)+h^(a-1)L_h u.        (C4)

In the kinetic stable application one may take p=2/sigma>=1 and the
old covariance Q_p from GC, or the diagonal choice in Section 6.
Choose a>=max(1,1/sigma) if the Cauchy core is to be no wider than the
natural Gaussian scales for h<=1. Indeed the exact Cauchy scaling is

    K_h=(D_h)_*K_1, D_h(x,v)=(h^(a+1)x,h^a v).      (C5)

This follows by substituting s=hu in C1 and using the degree-one
homogeneity of the Cauchy exponent. The Cauchy tails, not merely its
core width, are essential below.

## 2. Elementary polynomial lower bound for K_1

There are constants c,C>0, depending on d,a, such that K_1 has a
bounded smooth density k and

    k(z)>=c(1+|z|)^(-N), N=2d+2,
    ||k||_infinity<=C,
    int k(z)log(1+|z|)dz<=C.                         (C6)

Here is a direct proof of every property used. The function
`int_0^1 s^(a-1)|eta+s xi|ds` is continuous, homogeneous of degree
one, and strictly positive on the unit sphere in R^(2d). Its minimum
there is positive: vanishing would require eta+s xi=0 for almost
every s in an interval and hence xi=eta=0. Therefore its exponential
and all polynomial frequency multiples are integrable. Fourier
inversion gives a bounded smooth density.

For the lower bound choose separated closed intervals I_1,I_2 inside
(0,1), with their mutual distance at least c_0>0. Write

    q(w)=c'_d(1+|w|^2)^(-(d+1)/2), int q=1.

Since q(w)<=C_d |w|^(-d-1), for sufficiently small fixed kappa>0
the full Levy measure in C1 at h=1 dominates the sum of the two
finite measures

    kappa 1_(I_i)(s)ds q(w)dw, pushed by (s,w)->(s w,w).

Extract the two independent compound-Poisson components and retain
the event of exactly one jump in each. It has a fixed positive
probability. Conditional on slopes s_1 in I_1 and s_2 in I_2, their
sum is `(s_1 w_1+s_2 w_2,w_1+w_2)`. The inverse linear map is

    w_1=(x-s_2 v)/(s_1-s_2),
    w_2=(s_1 v-x)/(s_1-s_2),

and its absolute determinant is |s_1-s_2|^(-d). Both |w_i| are
bounded by C|z| uniformly over the separated intervals. The resulting
density is consequently at least c(1+|z|)^(-2d-2), uniformly in
the slopes. The remaining independent Levy law is a probability
measure; some fixed ball carries at least half its mass. Convolving
over that ball preserves the same lower bound. This proves the
first statement of C6 without requiring either jump to be large:
the extracted FINITE Cauchy-density component is dominated by the
stable measure even at small marks.

For the logarithmic moment, split the full Levy law at phase jump
size R/2, R>=1. Its large-jump intensity is at most C/R. The
remaining compensated symmetric martingale has second moment at
most CR, because |D_s w| is comparable to |w| for s in [0,1].
Chebyshev's inequality gives P(|Z|>R)<=C/R after adjusting constants.
Integrating this tail against (1+R)^(-1) proves the last statement
of C6; it also gives all positive moments of order less than one.

## 3. Translation entropy and the all-prior reverse bound

For equal-mass densities write

    D(g||f)=int g log(g/f).

By C6, the entropy of k is finite, and for any e in phase space

    D(k(.-e)||k)
       <=C+N log(1+|e|).                            (C7)

Indeed, after translating the integration variable, bound log k(z)
above by log||k||_infinity and -log k(z+e) by
`-log c+N log(1+|z+e|)`. The inequality
`1+|z+e|<=(1+|z|)(1+|e|)` and C6 finish the proof. This is an
ENTROPY comparison, not an asserted global relative-kernel bound.

Scaling C7 by C5 gives for a velocity shift w

    D(K_h(.-(0,w))||K_h)<=C+N log(1+|w|/h^a).       (C8)

Convolving both arguments by the same probability measure decreases
relative entropy, by the integral log-sum inequality. Normalize mu
by M and use G_Q*mu/M as that common probability. Then average C8
over the independent Bessel mark W. Convexity in the first argument
and E|W|<=(db/m)^(1/2) give

    D_rev(h):=D(g_h||f_h)
       <=M[C+N log(1+A h^(-a))], A=(db/m)^(1/2).   (C9)

The zero-mass case is trivial. For positive mass the functions are
strictly positive and smooth. C9 holds for EVERY finite prior, with
no phase density, entropy, support, or moment assumption on it.
The Bessel parameter m is fixed throughout.

## 4. The exact Gaussian reverse-carrier dissipation is now paid

Let Phi(f,g)=g log(g/f)-g+f. Its Hessian applied to common Gaussian
gradients is

    Hess Phi[grad(f,g),grad(f,g)]_B
                      =g |grad log(g/f)|_B^2.

For a symmetric phase Levy generator L with measure nu, put

    D_L(f,g)=(1/2)int dz int
       [grad Phi(Z(z+e))-grad Phi(Z(z))]
                  .[Z(z+e)-Z(z)]nu(de)>=0,
    Z=(f,g).                                         (C10)

The common evolution C4 has the entropy identity, or the corresponding
integrated lower-semicontinuous inequality for general finite priors,

    -D_rev'(h)=I_rev,B(h)+h^(a-1)D_(L_h)(f_h,g_h),
    I_rev,B=int g_h |grad log(f_h/g_h)|_B(h)^2.        (C11)

For smooth integrable inputs with convergent displayed currents this
follows by integration by parts and the symmetric jump pairing. For
arbitrary finite priors start on a positive auxiliary interval, use
the same positive convolution approximation in both components,
truncate the convex perspective and jump measures, and pass by the
nonnegative dissipation lower bounds. The finite entropy boundary C9
supplies the starting value. The integrated inequality suffices for
all estimates below; pointwise equality is not required by the claim.

For EVERY theta>0 and H>0 it follows that

    int_0^H h^theta I_rev,B(h)dh
      <=M H^theta [C+N log(1+A H^(-a))+Na/theta].    (C12)

The SAME bound holds with I_rev,B replaced by the sum on the right
of C11. To see it, integrate against h^theta on [epsilon,H]. The
lower boundary epsilon^theta D_rev(epsilon) tends to zero by C9;
the terminal term is nonpositive. For h<=H use

    log(1+A h^(-a))
       <=log(1+A H^(-a))+a log(H/h).

The two remaining elementary weighted integrals give C12 exactly.

In particular, for the natural Gaussian covariance Q_p from GC and
p=2/sigma, the FULL MATRIX-CARRIER g_h relative Fisher is integrable
with every positive auxiliary power. GC's threshold theta>p applied
to the Gaussian-only observer; it does not apply to this different
positive observer. This is not a replacement of f by g inside an
old estimate: C11 directly pays g.

## 5. Exact physical Cauchy commutator and its favorable combined sign

Let T=partial_t+v.grad_x, with Fourier convention exp(-i z.freq).
At a fixed auxiliary age h,

    T(K_h*mu)=K_h*(Tmu)+C_h^C(K_h*mu),
    symbol(C_h^C)=xi.grad_eta F_h.                   (C13)

Integration by parts in s gives, for a>1,

    C_h^C=-h^(a-1)L_h
                    +(a-1)int_0^h s^(a-2)L_s ds.  (C14)

For a=1 the missing lower endpoint is present and gives

    C_h^C=-L_h+L_0.                                (C15)

The derivative of |eta+s xi| is understood along the one-dimensional
s restriction; it is bounded and exists almost everywhere, so the
integration by parts is legitimate, including zeros. Consequently

    C_h^C+h^(a-1)L_h=R_h^C>=0 as a Levy generator,
    R_h^C=(a-1)int_0^h s^(a-2)L_s ds if a>1,
    R_h^C=L_0 if a=1.                               (C16)

The sign >=0 means a POSITIVE MARKOV generator, not a nonnegative
Fourier multiplier. For every common convex pair entropy its
integrated contribution is -D_(R_h^C)<=0. Thus the separate-Cauchy
Riesz transport term is avoided by using the SAME kinetic slopes.

C16 is a physical-PLUS-auxiliary cancellation. It is not licensed to
reverse the auxiliary characteristic, or to discard a boundary at
h=0 in a physical application. The observer remains independent of
physical time; no original row or history has been changed.

## 6. Full combined Gaussian identity and one positive matrix option

Writing C_h^G for the Gaussian transport commutator and A_h^G for
its auxiliary generator, the complete identity is

    (T+partial_h)(S_h*mu)
       =S_h*(Tmu)+(C_h^G+A_h^G)(S_h*mu)
                                      +R_h^C(S_h*mu). (C17)

For GC's Q_p, C_h^G=h^(p+1)Delta_x-h^p D_x.D_v, and
C_h^G+A_h^G has matrix

    [[(p+3)h^(p+1), -(p+2)h^p/2],
     [-(p+2)h^p/2, (p/2)h^(p-1)]] tensor Id.        (C18)

This matrix is NOT automatically positive for every p>=1. If a
positive common Gaussian matrix in C17 is desired, take instead

    Q_diag(h)=diag(h^(p+2)Id,h^p Id), p>=1.

Then the matrix of C_h^G+A_h^G is

    [[(p+2)h^(p+1)/2, -h^p/2],
     [-h^p/2, (p/2)h^(p-1)]] tensor Id,             (C19)

whose determinant in each coordinate is
`[p(p+2)-1]h^(2p)/4>0`. Its kinetic ellipticity constants depend
only on p. Both the auxiliary Gaussian B and the combined matrix
are positive. C9--C12 apply without change.

These are convolution identities on Schwartz inputs and distributions;
integrated physical entropy balances also require their actual source
and transport boundary currents to be justified. The common favorable
terms in C17 do not identify the rough physical nondivergence flux
with a common local diffusion on f and g.

## 7. What is improved and what remains

The new useful statement is C12: a directly paid Gaussian relative
Fisher with the POTENTIAL carrier g and every positive h weight, for
all original finite priors. The positive common kinetic Cauchy flow
creates this improvement and has the exact sign resource C16.

A fixed Student/Cauchy base followed only by Gaussian heat would
not give a uniform zero-base version of this repair. As its base
scale tends to zero, the point-prior densities and gradients converge
at each positive h to GC's Gaussian pair. Fatou then restores GC's
divergence for theta<=p. Here the polynomial tail varies with h
through the additional positive auxiliary generator in C4, and that
generator is retained in every identity.

No generic signed physical source is bounded here by its total
variation. The reverse perspective's derivatives contain g/f and
log(g/f), so the ACTUAL common-source test must be estimated before
using this entropy in physical time. The argument may instead use
C12 solely as an auxiliary resource inside another physical entropy.
No source test or unknown coefficient derivative is discarded.

Finally, Gaussian+Cauchy smoothing at positive h does not itself imply
phase or spatial absolute continuity of an unsmoothed original law.
The physical h-boundary, coefficient and carrier ledger, native exits,
and the original local theorem remain separate obligations.
