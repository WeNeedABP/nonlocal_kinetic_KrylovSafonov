# Independent audit of the cosine-shell actual-law uniqueness theorem

Date: 2026-10-29. Auditor: `/root/binary_current`.

**Verdict: NO_GAP_FOUND** in CFU1--6 with the displayed coefficient
class and its stated weak-Feller scope. The ODF interfaces used by CFU
were independently reconstructed below. ODF8's use of the inherited
GFD4 estimate is valid; the older terminal projection concentration
theorem behind GFD is retained as an established dependency rather
than re-proved in this audit.

Frozen sources read completely:

- `trace_cosine_shell_fourier_uniqueness.md` (CFU), Git blob
  `316e2ecae8f709b4aeb392beafb5d2961febe594`.
- `trace_odd_shell_dense_focal_actual_law.md` (ODF), Git blob
  `26f0baa47e3f371b0808a1996816069b6e59013d`.
- `../2026-10-28-continuation/general_closure_spacetime_fourier_decay.md`
  (GFD), stated frozen blob
  `efcc403996c11ec64ed7254e4ba93ea088fe686f`.

No source file was changed. This audit does not turn the endpoint
countertest into an occupation-singularity theorem or a classical
counterexample to the authoritative target.

## CU-A1. The literal infinite coefficient and its existence interface

The coefficient is

    k(t,x,v,w)=a0+epsilon sum_j
                  cos(n_j x+m_j(t)v)1_(E_j)(w),

where the even shells are disjoint and 0<epsilon<a0. The ODF choices
put its range inside the requested fixed ellipticity interval.
At each nonzero mark w at most one summand occurs. In particular the
sum is Borel and increment-even without requiring a summability
condition on the spatial frequencies or the phase slopes.

For each finite head, the state-dependent difference from the
translation-invariant reference specified in ODF2 is a nonnegative
finite-rate kernel. Finite proposal interlacing therefore supplies
an actual law and deterministic-time Borel kernels. This argument
works from an arbitrary deterministic starting point and time, not
only from the special uniform-position/Gaussian-velocity law used
for the endpoint singularity.

For a compact smooth phase test phi, the omitted shell contribution
has the bound

    ||(A-A_N)phi||_infinity
        <=C epsilon ||D_v^2 phi||_infinity
                                  M_(N+1)^(sigma-2).

The factor is obtained by integrating |w|^2 against nu inside
|w|<2/M_(N+1). Since sigma<2 it tends to zero. The physical
transport is the same in all operators. Uniform stable moment and
stopping-time increment estimates give tightness of velocity paths
and of their continuous transport integrals. The finite-head spatial
continuity and the countable deterministic sawtooth reset set suffice
to pass bounded integrated generators under a Skorokhod realization.
Thus the limiting generator is the literal displayed k, not a
relaxed control average.

For these compact tests transport is bounded: v is bounded wherever
grad_x phi is nonzero. The small-jump quadratic rate below delta is
O(delta^(2-sigma)), so a continuous velocity covariance is not created
by the limiting sequence. Evenness preserves the specified zero
symmetric-truncation drift. These checks justify the existence
premise used in CFU1 and CFU5.

## CU-A2. The free backward test and the exact integral equation

For a fixed terminal real frequency (xi,eta), put

    eta_s=eta+(t-s)xi,
    D(s,t)=exp[-a0 c_sigma integral_s^t |eta_r|^sigma dr].

Differentiation gives partial_s eta_s=-xi and
partial_s D=a0 c_sigma |eta_s|^sigma D. Hence in

    F(s,x,v)=D(s,t)exp[-i(xi x+eta_s v)],

the two terms containing xi v cancel between partial_s F and
v partial_x F. The remaining time derivative cancels a0 L0 F.
This cancellation is performed pathwise before expectation; it
does not assume E|V_s|<infinity.

Each actual shell term is

    -epsilon D(s,t) ell_j(eta_s)
                cos(n_j x+m_j(s)v)exp[-i(xi x+eta_s v)].

The symbol is evaluated at eta_s BEFORE the cosine frequency shift.
Expanding the cosine gives exactly the two shifts and the minus
sign in CFU2.2--3. Since

    sum_j ell_j(eta)<=c_sigma |eta|^sigma,

the summed drift is bounded on every fixed terminal interval.
One may localize the bounded test, apply the semimartingale formula,
and remove localization by its bounded drift and bounded endpoint
values. Equivalently its compensated jump term is square integrable
on that interval by the same stable symbol bound. There is no
unpaid first velocity moment or infinite-annulus interchange.

Thus EVERY actual law for this coefficient has the displayed
characteristic-function equation, at arbitrary real xi and eta.

## CU-A3. The contraction and finite-head convergence

On bounded Borel complex functions of (t,xi,eta), the kernel of T
is measurable. The countable sum and time integral are dominated
by c_sigma |eta_s|^sigma D(s,t). Its norm satisfies

    ||T f||_infinity
      <=(epsilon/a0)||f||_infinity,

because integrating partial_s D gives 1-D(0,t). This estimate is
uniform in the number of shells, the frequency magnitudes, and
the finite time horizon. Therefore (Id+T)f=F0 has exactly one
bounded solution, represented by its uniformly convergent Neumann
series. Characteristic functions are bounded by one, so they all
fall in this uniqueness class.

For finite heads T_N, pointwise convergence T_N f->T f for a fixed
bounded f follows from the same domination. In the induction for
T_N^r F0, the inner functions also vary with N; their uniform q^r
bound and their pointwise convergence at every shifted argument
permit dominated convergence again. The uniform geometric series
tail then passes the entire characteristic function. Only pointwise
frequency convergence follows, exactly as CFU states.

The use of arbitrary real frequencies is essential. Uniqueness of
integer Fourier modes alone would determine only the periodic
projection of position. CFU does not make that weaker substitution.

## CU-A4. The positive frequency representation

When all n_j are odd, multiplication by exp(i pi xi) changes the
sign of every shifted term, since exp(plus or minus i pi n_j)=-1.
Thus the translated characteristic solves f_tilde=F0_tilde+T f_tilde.
For the ODF initial law restricted to integer position frequencies,
the initial payoff is nonnegative. The resulting positive Neumann
series is precisely consistent with the odd/even sign rule in ODF.
No positivity for arbitrary real-frequency initial data is inferred.

The killed dual has total event rate a0 c_sigma |eta|^sigma and
genuine shift rate epsilon sum_j ell_j(eta). Killing is nonnegative,
and the conditional probability of a genuine shift at an event
is at most q=epsilon/a0<1. Along each affine segment the integrated
event rate is finite, since its current frequencies are finite.
After any finite number of shifts every selected frequency remains
finite, even though its magnitude need not have a uniform bound.
The probability of r successive genuine shifts is at most q^r;
hence infinitely many accepted shifts have probability zero.
This supplies the asserted nonexplosive killed construction.

Its payoff formula has the correct survival factor D(s,t).
It is a substochastic frequency representation, not a physical
coupling and not a total-variation contraction of physical laws.

## CU-A5. The path-law uniqueness step is justified

For every deterministic starting point and time, CU-A1 gives
existence and CU-A3 gives unique one-time marginals. Finite-head
one-time transition kernels are Borel in the starting point, and
their probability measures converge weakly pointwise to those
unique marginals. A pointwise weak limit of Borel probability
kernels is Borel; this provides P_(s,t)(z,.) before any assertion
of path uniqueness.

Condition any actual solution at a deterministic s on its past.
Disintegration of a countable martingale core makes the conditional
future a solution from (s,Z_s), outside a probability-zero set.
There are no deterministic jump atoms, because the compensator is
absolutely continuous in time. The unique one-time marginal from
that starting state must therefore be P_(s,t)(Z_s,.). Successive
conditioning determines every finite-dimensional distribution.
Those distributions determine the probability law on the stated
continuous-position/cadlag-velocity path space. This proves the
claimed path uniqueness and deterministic-time Markov property.
Mixtures then give the assertion for arbitrary initial probabilities.

For starting points z_l->z, initial moments on that compact sequence
and the same stable characteristic estimates give tightness.
Every subsequential limit solves the same literal martingale problem
from z by CU-A1's generator convergence argument. Path uniqueness
makes the limit unique, proving weak continuity in the starting
point. The stated weak-Feller consequence for bounded continuous
payoffs follows. No strong-Markov, strong-Feller, TV, or uniform
Holder conclusion is needed for this step or silently added.

## CU-A6. ODF endpoint information retained by the unique law

I also checked the ODF Fourier mechanism directly. For integer
output n, every nonzero Duhamel word must satisfy
n=sum_l zeta_l n_(j_l). All n_j are odd, so its perturbation
length r has the parity of n. Its remaining factors are
nonnegative for the specified initial Gaussian velocity transform.
All contributing terms therefore have sign (-1)^n. The finite-head
series is absolutely convergent at each fixed head, so selecting
one negative one-source term at odd output gives a valid nonlinear
upper bound for the actual Fourier coefficient.

At an assigned focus, the chosen one-source term has zero initial
velocity frequency and no pre-source damping. Setting r=T_j u
gives its coefficient

    d_j integral_0^1 ell(u)
       exp[-a0 c_sigma d_j u^(1+sigma)/(1+sigma)]du,
    1/2<=d_j<=1.

It has the uniform positive lower bound stated in ODF5. Continuous
position-path convergence passes each fixed focal mode to the
same infinite law. A nonvanishing sequence of real spatial Fourier
coefficients forces a singular component of at least that limiting
amplitude, by the Riemann--Lebesgue lemma and Lebesgue decomposition.

Continuity of each coefficient in t makes ODF7's open threshold
sets dense; their intersection is the stated dense G_delta set.
GFD4 gives a summable time integral of the squared coefficients
along the geometric frequency sequence, so that particular set
is null. The velocity beta moment gives continuity on time scale
c/n_j; combined with the same squared Fourier bound, the number
of covering intervals is at most C n_j^(1-epsilon_F). Summing
their s-th powers establishes ODF8's Hausdorff-dimension bound.
This inference is about the displayed limsup set, not all singular
times or the entire occupation measure.

## CU-A7. Audit conclusion and exact research boundary

CFU supplies uniqueness for ODF's literal infinite coefficient and
removes dependence of that endpoint construction on a choice of
subsequential martingale-problem solution. The proof remains valid
without a density estimate, as it should. In particular:

- Characteristic-function contraction does not give TV contraction.
- Weak continuity in the initial phase does not give a structural
  Holder modulus for bounded backward data.
- Dense exceptional singular endpoint times do not supply a
  nontrivial spatial tag on positive physical-time occupation.
- Neither source constructs the original exact unclipped sharp
  profile family needed to refute the authoritative classical claim.

The remaining all-time tag and classical-field interfaces are genuine
open obligations. No mathematical repair to the frozen CFU proof is
requested by this audit.
