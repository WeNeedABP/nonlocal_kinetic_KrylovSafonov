# What actual solution colors permit in the random-occupation identity

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; independent audit pending.

Source solution colors are legitimate semimartingale weights in RTO,
with their extra current paid by original Gamma. A SAME-physical-time
spatial translation of a receiving solution is different: its exact
identity contains the full collision flux through the intervening tube.
This note retains that term explicitly. It does not promote RTO/FKC to
an arbitrary moving selector or to same-clock solution comparison.

Complete inputs read: RTO frozen `443131e4a8be125956d5538e43d7340b05f17863`,
SCC frozen `0d690f820e8066b6467035ce38207542d83a888a`, SWG frozen
`1c02db07386fbc5d610fba530fecf2d691c95664`, and VS1--5 frozen
`59ae9843af5ab056e8dc9808e5e761868002d73b`.

## SWO1. A source solution is an allowed stochastic occupation weight

Use the original backward kinetic law, S_r=t_star-r and X'=-V, stopped
at an admitted tau<=T with bounded spatial range. Let 0<=f<=1 satisfy
the original equation with source h_f. Along that SAME law,

    C_r=f(S_r,X_r,V_r),
    dC_r=-h_f(S_r,X_r,V_r)dr+dM_r^f,
    d<M^f>_r=Gamma_K(f)(S_r,X_r,V_(r-))dr.

Write E_f=E integral_0^tau Gamma_K(f)dr and assume it is finite. For
H_epsilon(v)=chi_epsilon(v)/v, the exact product decomposition is

    d(C H_epsilon(V))
      =[C L_K H_epsilon-h_f H_epsilon
                                  +Gamma_K(f,H_epsilon)]dr+dM^{fH},

with

    |Gamma_K(f,H_epsilon)|
                    <=Gamma_K(f)^(1/2) Gamma_K(H_epsilon)^(1/2),
    Gamma_K(f H_epsilon)
                    <=C epsilon^(-2)Gamma_K(f)
                         +C epsilon^(-2-sigma).    (SWO1.1)

These are the full original jump products, including all residual jumps.
The compensated drift of C is the actual PDE source, not zero by fiat.

Apply RTO's translation-primitive argument to the random colored measure

    eta_s^f=integral_0^(s wedge tau) C_r delta_(X_r)dr.

The same spatial strip martingale proof, now for M^{fH}, gives for
d=|Delta|<=1

    E sup_(s<=T)||tau_Delta eta_s^f-eta_s^f||_TV
      <=C[epsilon^kappa+d epsilon^(-1-sigma)
          +d epsilon^(-1) E integral_0^tau |h_f|dr
          +d epsilon^(-1-sigma/2) sqrt(T E_f)
          +sqrt(d)(epsilon^(-1-sigma/2)
                                      +epsilon^(-1)sqrt(E_f))]. (SWO1.2)

Spatial-range and T factors are included in C. The low-velocity term is
bounded by the original slab occupation because 0<=C<=1. Thus bounded
source and energy budgets give a positive-power random spatial
translation modulus for source-colored occupation as well.

This is a theorem about translating the measure with its ORIGINAL color
attached. It does not replace C_r by f(S_r,X_r+Delta,V_r), and does not
estimate a time-dependent test applied at a shifted position.

## SWO2. A receiving translation at the SAME physical time

Let g be another bounded classical observable, 0<=g<=1, satisfying

    (partial_S+u partial_x)g=L_K g+h_g

at all receiving states below. The application g=f is allowed. Fix a
receiving velocity u in a compact interior interval, and choose a small
spatial increment Delta so the entire segment X_r+[0,Delta] is admitted
before tau. For negative Delta use oriented integrals. Put

    A_Delta g(S,x,u)=integral_0^Delta g(S,x+z,u)dz,
    H=H_epsilon(V-u),
    D_Delta g=g(S,X+Delta,u)-g(S,X,u).

Because g's receiving velocity u is fixed while the ACTUAL path moves
with source velocity V, its exact derivative along that path is

    d[A_Delta g(S_r,X_r,u)]/dr
      =-(V_r-u)D_Delta g
         -integral_0^Delta [L_K g+h_g](S_r,X_r+z,u)dz. (SWO2.1)

The operator in the last integral is the FULL original operator at
the receiving base (S_r,X_r+z,u). It is not L_K at the actual source
velocity V or at the unshifted position X_r.

For C=1, stopped Ito of A_Delta g times H gives exactly

    E integral_0^tau chi_epsilon(V-u) D_Delta g dr
      =E[(A_Delta g)H]_0-E[(A_Delta g)H]_tau
         +E integral_0^tau (A_Delta g)L_K H dr
         -E integral_0^tau H integral_0^Delta L_K g(S,X+z,u)dz dr
         -E integral_0^tau H integral_0^Delta h_g(S,X+z,u)dz dr. (SWO2.2)

All endpoint records use the actual stopped state. The expectation of
the martingale is zero by the bounded primitive, the H estimates and
the original stopping convention.

## SWO3. The actual source-color multiplier adds only a paid cross current

More generally multiply by the source color C=f(S,X,V) from SWO1. In
the product C (A_Delta g)H, the extra terms are exactly

    -(A_Delta g)H h_f dr
                  +(A_Delta g)Gamma_K(f,H)dr.      (SWO3.1)

The factor A_Delta g has no source-velocity jump, so no other jump cross
term occurs. Its uniform bound |A_Delta g|<=|Delta| gives

    E integral_0^tau |A_Delta g| |Gamma_K(f,H)|dr
                    <=C |Delta| epsilon^(-1-sigma/2) sqrt(T E_f). (SWO3.2)

Thus the complete weighted identity is SWO2.2 with C multiplying each
existing term, plus SWO3.1 in the time integral. It is a source-specific
current formula with actual Gamma payment, not a hypothetical energy
bound along an auxiliary receiving path.

## SWO4. The exact remaining same-clock collision flux

Average u against a fixed bounded compactly supported probability density
H_U, and define the signed same-clock action

    J_Delta^C=E integral_0^tau C_r integral H_U(u)
          [g(S_r,X_r+Delta,u)-g(S_r,X_r,u)]du dr.

Define the retained interior flux

    F_Delta,epsilon^C=E integral_0^tau C_r integral H_U(u)H_epsilon(V_r-u)
                      integral_0^Delta L_K g(S_r,X_r+z,u)dz du dr.

The receiving average improves all three inverse-velocity costs. First,
pointwise in the source V,

    integral H_U(u)1_(|V-u|<=2epsilon)du
                                  <=4||H_U||_infinity epsilon.

Thus no velocity-slab theorem is needed to remove chi_epsilon in this
AVERAGED statement. Also, uniformly in V,

    integral H_U(u)|H_epsilon(V-u)|du<=C log(e/epsilon),
    integral H_U(u)|L_source H_epsilon(V-u)|du<=C epsilon^(-sigma),
    integral H_U(u)Gamma_source(H_epsilon(V-u))du
                                      <=C epsilon^(-1-sigma). (SWO4.1a)

Here source means the ACTUAL source kernel, held fixed while u is
integrated. To check the second bound, the full-line L1 norm of the
second difference of H_epsilon is at most C(w/epsilon)^2 for |w|<=
epsilon, and at most C log(e|w|/epsilon) for |w|>epsilon. For the latter
split the spatial integral at 2|w|: the inner part integrates 1/|z|
outside the epsilon cutoff and the outer part uses H''=O(|z|^(-3)).
Integration against the stable upper kernel gives C epsilon^(-sigma).
For the last bound, ||H_epsilon||_2^2<=C epsilon^(-1) and
||H_epsilon'||_2^2<=C epsilon^(-3), so the squared first-difference norm
is at most C min(w^2 epsilon^(-3),epsilon^(-1)); integrate in w. The
first bound follows directly from the compact support and boundedness
of H_U, including arbitrary exit overshoots in V.

Cauchy--Schwarz in u now replaces SWO3.2's inverse-velocity factor by
epsilon^(-(1+sigma)/2). Consequently the rigorous averaged estimate is

    |J_Delta^C+F_Delta,epsilon^C|
      <=C[epsilon+|Delta|epsilon^(-sigma)
           +|Delta|log(e/epsilon)T(||h_f||_infinity+||h_g||_infinity)
           +|Delta|epsilon^(-(1+sigma)/2)sqrt(T E_f)]. (SWO4.1)

The endpoint logarithm is absorbed by the displayed |Delta|epsilon^(-sigma)
term. In particular epsilon=|Delta|^(1/(1+sigma)) gives the paid error
C|Delta|^(1/(1+sigma))+C sqrt(|Delta| T E_f), plus the displayed source
logarithm. The full interior flux is still present.

For C=1 omit h_f and E_f. In the derivative of H, L_K is always the
ACTUAL source generator. In F_Delta,epsilon^C, it is always the full
receiving generator at the shifted position. Those roles are not
interchanged.

RTO controls the translation of eta_s^f and FKC can compare certain
time-averaged spatial occupations. Neither bounds F_Delta,epsilon^C:
the integrand retains the actual physical clock and receiving collision
operator through the moving spatial tube. Dropping this term would
amount to suppressing the PDE's full interior L_K g contribution.

SWO1 is therefore a positive extension to legitimate stochastic color
weights, and SWO4 is a precise same-clock reduction. The collision flux
still needs a solution-specific upper estimate. The full target remains
unresolved.
