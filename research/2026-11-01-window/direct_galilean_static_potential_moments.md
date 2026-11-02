# Conditional static spatial potentials and explicit time-variation cost

Date: 2026-11-02, within the fixed research window.
Author: `/root/direct_route/audit_ock`.
Status: proved auxiliary consequences of GCO. Physical time remains in
the additive functional, but its spatial test is static or has the
explicit temporal regularity paid below. No arbitrary spacetime-source
Krylov estimate is asserted.

Dependency: `direct_galilean_collapsed_occupation.md` (GCO), frozen blob
`b692a41d14d5a87192345bbba0ab9a31dbc10e64`. Its stopping-time input is
proved by initial-event conditioning of the shifted compensator law,
not by a Markov assumption.

## GSP1. Exact conditional input and horizon convention

Work in dimension one with the actual lower-active, increment-even
stable-comparable kinetic law in GCO. Choose

    kappa=min(2,1+sigma),
    1<q<1+min(beta/kappa,sigma),
    theta=[1-(q-1)/sigma]/q in (0,1),  q'=q/(q-1).

For a bounded stopping time S, a deterministic h in (0,1] with
`S+h<=T` almost surely, any finite F_S-measurable constant slope c,
and any nonnegative fixed `phi in L^(q')(R)`, GCO gives

    E[integral_0^h phi(X_(S+u)-c u)du | F_S]
                       <=K h^theta, K=C_q ||phi||_(q').       (GSP1)

All constants are independent of S, its initial state, and c. The
same estimate holds for F_S-measurable spatial tests whose Lq' norm
is bounded by the displayed deterministic value: first take simple
initially measurable tests and then use the conditional spatial
density from GCO. This does not include a future-selected spatial
test. Translations of phi by known initial quantities are allowed.

When a restart occurs within `[S,S+h]`, the future horizon is the
known remaining length. For the deterministic elapsed times used in
the proof below, that remaining length is deterministic. Restriction
to `{S<=T-h}` is made once at the source time if needed.

## GSP2. All moments with a fractional-factorial denominator

Put `Y_u=X_(S+u)-c u` and

    A_h=integral_0^h phi(Y_u)du.

Then, for every integer n>=1, almost surely,

    E[A_h^n | F_S]
      <= n! [K Gamma(1+theta)]^n h^(n theta)
                                      /Gamma(1+n theta).      (GSP2)

For n=1 this is GSP1. Suppose the claim is proved for n-1. At elapsed
time u, apply it after S+u to the future integral through S+h. The
original c is F_(S+u)-measurable, and the frame difference is a known
translation of the spatial test, so its Lq' norm is unchanged. The
pathwise identity for powers of a nonnegative time integral gives

    E[A_h^n | F_S]
      <= n! [K Gamma(1+theta)]^(n-1)/Gamma(1+(n-1)theta)
            * E[integral_0^h phi(Y_u)(h-u)^((n-1)theta)du | F_S].

The conditional cumulative mean `F(v)=E[A_v|F_S]` satisfies
`F(v)<=K v^theta` simultaneously in v: use rational v and continuity
of the positive time-integral measure. For n>1, integration by parts
against the decreasing weight `(h-u)^((n-1)theta)` yields

    integral_0^h (h-u)^((n-1)theta)dF(u)
       <= K theta integral_0^h u^(theta-1)(h-u)^((n-1)theta)du
       = K Gamma(1+theta)Gamma(1+(n-1)theta)
                                      h^(n theta)/Gamma(1+n theta).

The endpoint at u=h is zero and F(0)=0. Substitution proves GSP2.
Begin with bounded nonnegative phi and pass by monotone truncation;
all conditional integrals are justified by Tonelli. No independence
of successive visits or a future-path conditioning is used.

In particular, for every lambda>=0,

    E[exp(lambda A_h)|F_S]
      <= sum_(n>=0) [lambda K Gamma(1+theta)h^theta]^n
                                      /Gamma(1+n theta) < infinity. (GSP3)

The convergence follows directly from Stirling's formula. The same
formula bounds the series by

    C_theta exp(C_theta h (lambda K)^(1/theta)).      (GSP4)

Constants can be enlarged to cover lambda K h^theta<=1. A source-time
event A in F_S multiplies any unconditional consequence by P(A).
There is no analogous assertion for arbitrary current-time sources
whose spatial sections are chosen from the future path.

## GSP3. An actual time-dependent test with its derivative paid

Let phi(u,x) be deterministic and smooth, compactly supported in x,
for 0<=u<=h. The fundamental theorem in time gives pointwise

    |phi(u,x)|<=|phi(h,x)|+integral_u^h |partial_v phi(v,x)|dv.

Apply GSP1 separately to the fixed spatial tests at each v and use
conditional Tonelli. The result is the actual-path estimate

    E[integral_0^h |phi(u,Y_u)|du | F_S]
      <= C_q h^theta ||phi(h,.)||_(q')
             +C_q integral_0^h v^theta
                                  ||partial_v phi(v,.)||_(q')dv. (GSP5)

For an unconditional deterministic buffered interval, GCO6 instead
gives the same assertion with theta replaced by 1/q. These formulas
also hold for pointwise absolutely continuous tests with an actual
measurable derivative satisfying the displayed integrability, by
the same pointwise identity. Piecewise constant tests have the
corresponding sum over their jumps.

One must not extend GSP5 to an arbitrary Borel representative merely
because `u -> phi(u,.)` is a zero or regular equivalence class in
Lq'. A spacetime-null set can have zero spatial section at every u
and still carry a singular joint occupation law. Such an extension
would assume precisely the unresolved joint density property.

## GSP4. A direct primitive-BV estimate for nonnegative tests

There is a separate useful estimate requiring only the stable upper
row and buffered unconditional velocity PTC. Fix a Galilean slope c
and set `D_t=X_t-c t`, `Y_t=psi(V_t-c)` as in GCO. For a nonnegative
smooth spatial test phi(t,x), define

    F(t,x)=integral_(-infinity)^x phi(t,y)dy,
    M=b-a,
    K=||F(a,.)||_infinity+||F(b,.)||_infinity
          +integral_a^b [||partial_t F(t,.)||_infinity
                                      +||F(t,.)||_infinity]dt.

Product Ito for `Y_t F(t,D_t)` proves

    E integral_a^b psi(V_t-c)(V_t-c)phi(t,D_t)dt <= C K. (GSP6)

If additionally `0<=phi<=1`, splitting at `|V_t-c|=epsilon` gives

    E integral_a^b phi(t,D_t)dt
                   <= C M epsilon^beta+C K epsilon^(-2),
                                                   0<epsilon<=1. (GSP7)

For K<=M, optimization gives `C M^(2/(beta+2)) K^(beta/(beta+2))`;
for K>M use the trivial mass M. Actual BV primitives are allowed by
the Stieltjes product formula with their total variation in the
uniform norm. The term `partial_t F` is an explicit price for moving
the spatial test. It cannot be discarded or bounded by spacetime
Lebesgue measure for general Borel source sets.

## GSP5. Scope

GSP2--4 are genuine lower-active conditional additive-functional
bounds for static spatial potentials, valid after arbitrary bounded
stopping times. GSP5--7 retain exactly the temporal cost of a varying
test. Neither argument produces a density of the original joint
`dt dx` occupation, nor of its current rational velocity observation.
The target arbitrary-row spatial occupation gate remains open.


## GSP6. Exact non-implication for the no-delay conclusion alone

For `sigma<=1`, the deterministic trajectory `X_t=t^2`, `V_t=2t`
provides a finite, elementary scope test. It is not an admissible
lower-active law: it has a nonzero continuous velocity drift and no
stable jumps. Nevertheless it satisfies the no-delay conditional
static-spatial bound GSP1, uniformly over every starting time and
initially known constant Galilean slope, with the same theta range.

Indeed, after any start S and slope c, the map of elapsed time is a
quadratic `u -> u^2+a u+b` on `[0,h]`. Split at its vertex. The density
of its pushforward of du is the sum of at most two reciprocal absolute
derivatives. For `1<q<2`, change of variables on those monotone pieces
and `(r_1+r_2)^q<=2^(q-1)(r_1^q+r_2^q)` give

    ||r||_q^q <= C_q integral_0^h |u+a/2|^(1-q)du
              <= C_q h^(2-q).

Thus its static Krylov exponent is `2/q-1=1-2/q'`. For sigma<=1,

    1-2/q' >= 1-(1+1/sigma)/q' = theta.

For h<=1 this implies GSP1, and its restarts imply GSP2--5. Its joint
occupation is still supported on the parabola in spacetime. Hence
those no-delay conclusions alone cannot imply joint absolute
continuity, even when given conditionally after every stopping time
and uniformly over known Galilean slopes.

Crucially, this example does NOT satisfy the entire delayed GCO10
family. Fix ell>0 and take h much smaller than ell, choosing c tangent
inside the delayed window. Its qth density norm is of order h^(2-q),
which exceeds the GCO10 bound of order h as h tends to zero. The full
delayed estimate and the conditional velocity compensator therefore
retain information that this diagnostic deliberately lacks.
