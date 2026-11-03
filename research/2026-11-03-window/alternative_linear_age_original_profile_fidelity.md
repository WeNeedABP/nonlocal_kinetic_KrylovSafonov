# Linear source-age fidelity has no inverse-age time-integral loss

Date: 3 November 2026. Author: `/root/alternative_mechanism`, following
the original-martingale/source-count test proposed by `/root`.
Status: complete auxiliary martingale estimate; independent audit requested.
The time-integrated fidelity bound is uniform in the source age. The
unnormalized age-weighted quadratic jump energy has a different, explicit
inverse-age factor and is NOT claimed to share that bound.

## LAF1. Actual martingale and genuine source clock

Work on one actual probability space with fixed finite horizon T. Let I
be an immutable initial-measurable label and let M be a TRUE square-
integrable martingale in the original filtration. Put

    Y_t=M_t-I,       Delta=E|Y_T|^2.

Thus Y is a true square-integrable martingale in that SAME filtration.
Let N_t count an actual finite source with deterministic compensator
`lambda_0 dt`. Its genuine event times are tau_1,tau_2,... . The clock is
Poisson with mean `m=lambda_0 T` at T, but it need not be independent of
M, I, the physical state, or the original kernel response.

Define the seeded linear source age exactly as in CST:

    T_eta(t)=lambda_0 exp(-t/eta)
                +eta^(-1) sum_(tau_j<=t) exp[-(t-tau_j)/eta].   (LAF1)

No kinetic or row assumption is needed for the martingale inequalities
below. Their intended application is the actual original pure-jump
full-row profile martingale. No change of law occurs.

## LAF2. Conditional Jensen at genuine source stops

For any bounded stopping time tau<=T and deterministic u>=0,
conditional Jensen/optional sampling give, on `{tau+u<=T}`,

    E[|Y_(tau+u)|^2 | F_tau]
                                <=E[|Y_T|^2 | F_tau].         (LAF2)

One may apply optional sampling to `(tau+u) wedge T`; its square is a
submartingale, and the event in question is F_tau-measurable. Integrating
the nonnegative exponential weights, with the actual remaining horizon,
therefore yields

 E[integral_tau^T eta^(-1)exp[-(t-tau)/eta]|Y_t|^2dt | F_tau]
    <=[1-exp(-(T-tau)/eta)]E[|Y_T|^2 | F_tau]
    <=E[|Y_T|^2 | F_tau].                                    (LAF3)

A conditional maximal inequality would also work, with a factor four;
LAF3 avoids that unnecessary loss. It does not condition on a future
source count or use that count inside a predictable compensator.

For each genuine tau_j, the indicator `{tau_j<=T}` belongs to F_(tau_j).
The tower property and nonnegative summation give EXACTLY

 E sum_(tau_j<=T) E[|Y_T|^2 | F_(tau_j)]
                         =E[N_T |Y_T|^2].                    (LAF4)

The future-dependent count appears only after this valid stopping-time
calculation. It is not declared independent of the terminal error.

Since `E|Y_t|^2<=Delta`, LAF1--4 prove

    E integral_0^T T_eta(t)|Y_t|^2dt
      <=lambda_0 eta(1-exp(-T/eta))Delta
                                 +E[N_T |Y_T|^2].            (LAF5)

In particular the first term is at most
`lambda_0 min(eta,T)Delta`. The estimate is UNIFORM as eta tends to zero.
For the unseeded age, simply omit the first term.

## LAF3. Actual count tails pay the terminal correlation

Several precise payments are available. None assumes count/error
independence.

If `|Y_T|<=B` almost surely, exponential Poisson tails give

    E[N_T |Y_T|^2]
       <=C_m Delta log(e B^2/Delta),                         (LAF6)

with the value zero when Delta=0. For example, split at an integer n:

    E[N_T |Y_T|^2]
       <=n Delta+B^2 E[N_T 1_(N_T>n)],
    E[N_T 1_(N_T>n)]<=exp(-n) E[N_T exp(N_T)].

The last expectation is finite and depends only on m. Choosing
`n>=log(e B^2 E[N_T exp(N_T)]/Delta)` proves LAF6 after a fixed adjustment
for small n. The looser Cauchy bound
`E[N_T|Y_T|^2]<=sqrt(E N_T^2) B sqrt(Delta)` is also valid.

A uniform terminal fourth moment is sufficient even without bounded Y.
Write `F4=E|Y_T|^4<infinity`. The same split and Cauchy--Schwarz give

    E[N_T |Y_T|^2]
      <=n Delta+sqrt(F4) sqrt(E[N_T^2 1_(N_T>n)])
      <=n Delta+C_m sqrt(F4)exp(-n/2).

Since `Delta<=sqrt(F4)`, a choice
`n>=2log(e C_m sqrt(F4)/Delta)` yields

    E[N_T |Y_T|^2]
       <=C_m Delta[1+log(e sqrt(F4)/Delta)].                  (LAF7)

Thus a structural fourth-moment bound plus small Delta gives a nearly
linear fidelity estimate, uniformly in eta. Merely knowing a small
second moment, with no further tail payment, does not bound its
correlation with an unbounded count by a universal function of Delta.

## LAF4. Return to the ORIGINAL profile with its actual forcing

Suppose the actual original profile has representation

    M_t=U(t,X_t,V_t)-integral_0^t f(r,X_r,V_r)dr,

with `||f||_infinity<=F`. This is the unchanged original profile, not a
solution recomputed for a selected or tilted row. Since
`|U-I|^2<=2|M-I|^2+2T^2 F^2` and `E T_eta(t)=lambda_0`, LAF5 gives

 E integral_0^T T_eta(t)|U(t,X_t,V_t)-I|^2dt
   <=2lambda_0 min(eta,T)Delta+2E[N_T|Y_T|^2]
                                      +2lambda_0 T^3 F^2.    (LAF8)

Either LAF6 or LAF7 pays the count correlation under its stated terminal
tail premise. The result permits eta to be arbitrarily small relative
to Delta for THIS time-integrated fidelity functional. It does not
assert that every other weighted source or receiver error has that
freedom.

An alive restriction in this nonnegative time integral can only decrease
its value when it is a genuine subpopulation of the same original law.
If a localization is required to obtain a true martingale or a terminal
fourth-moment bound, apply the statements to the actual stopped variable
`Y_(T wedge zeta)`, including its true postevent overshoot. Its Delta and
F4 must be the paid stopped quantities. No clipped endpoint or missing
death face is substituted for that terminal variable.

## LAF5. The full quadratic energy has a distinct inverse-age factor

Let [M] be the actual quadratic variation, including all original jumps.
The predictable age T_(eta,t-) is the correct weight for its compensator.
Its decomposition contains only PAST source events, so the source at tau
does not weight its own simultaneous profile jump by the newly born
`eta^(-1)` term. Nonnegative Fubini gives

 E integral_(0,T] T_(eta,t-) d[M]_t
   <=lambda_0 E[M]_T
       +eta^(-1) E sum_(tau_j<=T) ([M]_T-[M]_(tau_j)).

The conditional martingale isometry at each genuine tau_j implies

    E[[M]_T-[M]_(tau_j) | F_(tau_j)]
        =E[|Y_T|^2 | F_(tau_j)]-|Y_(tau_j)|^2
        <=E[|Y_T|^2 | F_(tau_j)].

Using LAF4 and `E[M]_T<=Delta` proves

    E integral_(0,T] T_(eta,t-) d[M]_t
          <=lambda_0 Delta+eta^(-1)E[N_T|Y_T|^2].              (LAF9)

Equivalently its NORMALIZED version obeys

    eta E integral T_(eta,t-)d[M]_t
                  <=eta lambda_0 Delta+E[N_T|Y_T|^2].          (LAF10)

For the actual jump profile, compensation identifies the left side with
the corresponding original full-row jump-energy integral. The true
incoming T_pre is retained. This proves no eta-uniform bound for the
UNNORMALIZED energy in LAF9. An application of FCW/PWF or a physical
receiver lower-floor estimate that needs that energy must keep this
factor and choose its diagonal accordingly.

## LAF6. Current-transfer relevance and exact remaining distinction

CST transfers the complete original EWR spatial current to the LINEAR
age population on a legal eta/copy-horizon diagonal. LAF8 supplies its
actual original-profile time fidelity without an inverse-age loss.
LAF9 supplies a separate explicit upper bound for its row energy.
Together these are genuine same-law interfaces, not fidelity for a new
solution or an unnormalized selected single-slab law.

They do not make CST's current vanish and do not by themselves pay a
macroscopic sum of FCW's short-slab pressure terms. They also do not
identify the linear population with RBE/FPE's nonlinear posterior-age
entropy population. Any use of the latter still needs its own exact
current/source relation.

Source: CST, `alternative_centered_source_age_spatial_current_transfer.md`,
`884c5052649665bcac71244547ff76267aeabbb1`, for the exact age and current
conventions. LAF2--10 are derived above from original martingale and
source-clock identities. No external density theorem is used.
