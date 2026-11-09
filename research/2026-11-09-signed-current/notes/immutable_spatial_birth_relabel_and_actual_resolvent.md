# An immutable spatial birth label is almost invariant under the actual resolvent

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: IBR.
Status: **written exact relabeling and actual-resolvent estimate; independent audit requested**.

The common spatial decoder from HSA can be assigned ONCE at the actual
birth and then kept immutable. Its small mismatch with the original tag
is stable under every later observation, with no derivative of the
decoder. The new birth label has zero birth risk and a paid own EBT
trace. This gives a precise time-retaining almost-invariance statement
for the actual random-age kinetic resolvent. It is not yet a
communication or spectral-gap theorem for that resolvent.

## 1. Exact setting and the single relabeling

Use HSA's compact incoming/receiving first source, birth interval
`[a,b]`, fixed terminal `T>b`, selected event `E={S<=b}`, and unchanged
common pointwise physical row. Let `I` be the original immutable bit.
Keep the exponentially surviving occupation `M`, interior arrival
`A=M/h`, and complete true death record at

    D_h=min(S+Exp(h),T).

The exponential clock is independent and observed causally. Write
`mathfrak B` and `mathfrak A` for the complete tagged birth and death
records, retaining physical time and the true terminal phase.

Assume HSA's native budget `D`, and choose

    h=D^theta,       0<theta<1/2,
    R^sigma=h/sqrt(D).

Its deterministic binary spatial decoder `chi_R(t,x)` satisfies

    epsilon_B:=P(E,I!=chi_R(S,X_S))
       <=C[D+h sqrt(D)],
    P(E,I!=chi_R(D_h,X_(D_h)))
       <=C sqrt(D)+exp(-(T-b)/h).                   (IBR1)

The terminal value of `chi_R` can be chosen Borel arbitrarily on any
remaining ordinary null set; its entire capped contribution is bounded
by the displayed terminal mass. At birth its value is fixed by the
bounded incoming-source compensation convention in SAD/HSA.

Now define, only for the selected postbirth population,

    J=chi_R(S,X_S).                                  (IBR2)

Keep `J` constant along that actual descendant. It is determined by
the birth time and position before the receiving velocity is sampled;
position is continuous at the actual source jump. Hence the exact
product birth measure, recolored by `J`, is

    B^J(ds,dx,dv,dj)
      =kappa m_s^tot(dx) r_b(v)dv ds
                        delta_(chi_R(s,x))(dj).     (IBR3)

The first-source survival and any permitted prebirth alive flag remain
in `m_s^tot`. No receiving-velocity-dependent selection has been added.

After birth, `J` is an immutable label for the SAME common continuation
`Q`. It is not claimed to have been an initial Markov tag before `S`.
All postbirth laws and untagged measures `B,M,A` are unchanged by this
recoloring. Their birth, occupation, and death colored measures are
denoted with superscripts `I` or `J` when necessary.

## 2. Observation-stable errors and preserved tag masses

The mismatch event `{I!=J}` is now fixed once at birth. Therefore

    P(E,I!=J)=epsilon_B,
    int 1_(I!=J)dA <=epsilon_B,
    int 1_(I!=J)dM <=h epsilon_B.                   (IBR4)

The complete death record, including the cap, has mismatch exactly
`epsilon_B`. These statements are pathwise survival-weight identities,
not error estimates for a time-varying decoder along the path.

For any one common observation channel `C`, including a channel that
also keeps or hides the birth time or age, binary quadratic loss gives

    |Risk(I|C)-Risk(J|C)|<=mass(I!=J).               (IBR5)

Indeed the loss difference against every estimator in `[0,1]` is
bounded by `1_(I!=J)`, and one minimizes in both directions. Thus
the complete birth and arrival risk replacements cost at most
`epsilon_B` each, uniformly in every copy floor. The corresponding
integrated interior-occupation replacement costs at most
`h epsilon_B`; for `N=M/h` it costs at most `epsilon_B`.
Any extra bounded scalar/output weight costs its displayed supremum
norm. A denominator floor `eta` costs `1/eta`.

In particular, the difference between the copied BIRTH/ARRIVAL
source-risk increments for `I` and `J`, divided by `h`, is bounded by

    2epsilon_B/h<=C[D/h+sqrt(D)].                   (IBR6)

This is an observation-stable statement about the immutable relabeling.
It does not by itself compare the two occupation posteriors on the
birth prior, or control a difference of their coefficient currents.

The total birth/death tag masses obey

    |p_i^J-p_i^I|<=epsilon_B.                        (IBR7)

At each ordinary physical time, the interior arrival tag-mass difference
has the uniform bound

    |N_t^J(tag=i)-N_t^I(tag=i)|<=epsilon_B/h.        (IBR8)

This follows directly from the occupation weight
`h^(-1)1_(S<=t)exp(-(t-S)/h)<=1/h`.
Thus FPC/HSA's structural per-time interior tag balance survives the
relabeling once `epsilon_B/h` is small. The untagged moment bounds are
unchanged, so a fixed-positive-copy coarse overlap floor remains
available on the same fixed interior birth-time strip where it was
available for `I`.

## 3. Its own birth trace and native budget

The true posterior of `J` under the full birth record is exactly

    beta_B^J(s,x,v)=chi_R(s,x),
    Risk_J(mathfrak B)=0.                            (IBR9)

The birth-to-death future is the common family and independent
exponential clock. EBT's proof applies to any label determined at
birth whose subsequent conditional future has this common law; it
does not require a Markov-state posterior before birth. The sentinel
future posterior before `S` is now exactly the birth bit in IBR9.

By IBR5 and the original OPS estimator at the true death record,

    Risk_J(mathfrak A)
       <=Risk_I(mathfrak A)+epsilon_B
       <=4rho_I(T)+epsilon_B
       <=C[D+h sqrt(D)].                            (IBR10)

Let `u_J(t,z)=dM_1^J(t)/dM_t` and let `u_J^tr` be its canonical
ordinary alive receiving trace from the EBT construction. The complete
birth-plus-physical-jump estimate becomes

    int B(dt,dz)|chi_R(t,x)-u_J^tr(t,z)|^2
      +int_0^T int M_t(dz) int q(t,z,w)
          |u_J^tr(t,z+(0,w))-u_J(t,z)|^2nu(dw)dt
       <=Risk_J(mathfrak A)
       <=C[D+h sqrt(D)].                            (IBR11)

The actual row and every receiving tail remain. The canonical field
is this new occupation posterior; it is not an ordinary original-law
posterior evaluated on an unrelated receiver.

Its own maximal and stopping-time conclusions have the same budget
by the EBT/OPS reverse-martingale argument. For a fixed genuine
independent velocity source `r_H` and TFV's oblique observation,
EBT15 further gives the averaged fine-face estimate

    limsup_(tau->0) int_K
         Risk_J((M_(L-tau)/h)*k_tau)dL
       <=C_H[(D+h sqrt(D))+(D+h sqrt(D))/h]
       <=C_H sqrt(D),                              (IBR12)

on a strict terminal-time interval `K`, for small `D` and fixed `H`.
Only the one-sided fine face is asserted. The copy floor is chosen
after the fixed native law and `h`; no polynomial floor rate follows.

## 4. The actual spacetime resolvent and almost invariance

For a bounded Borel function `phi(t,x)`, define the ACTUAL capped
kinetic resolvent started from `(s,x,v)` by

    (K_h^T phi)(s,x,v)
      =int_0^(T-s) h^(-1)e^(-u/h)
           Q_(s,s+u)[phi(s+u,X)](x,v)du
         +e^(-(T-s)/h)Q_(s,T)[phi(T,X)](x,v).       (IBR13)

This is one probability channel into the retained physical time and
position. It uses the actual `q` throughout; there is no free-flight
replacement, frozen coefficient, or separate receiving row.

Because `chi_R(s,x)` is either zero or one,

    |(K_h^T chi_R)(s,x,v)-chi_R(s,x)|
       =K_h^T[|chi_R(t,X)-chi_R(s,x)|](s,x,v).       (IBR14)

Strong Markov conditioning at the true birth and IBR1--2 therefore
give the exact common-measure estimate

    int B(ds,dx,dv)
         |(K_h^T chi_R)(s,x,v)-chi_R(s,x)|
      =P(E,chi_R(D_h,X_(D_h))!=J)
      <=C sqrt(D)+exp(-(T-b)/h).                    (IBR15)

It follows that the resolvent difference quotient satisfies

    ||(K_h^T chi_R-chi_R)/h||_(L^1(B))
       <=C sqrt(D)/h+exp(-(T-b)/h)/h ->0.            (IBR16)

This is velocity-resolved at the product birth measure: a bounded
measurable velocity weight can be inserted on the left pairing at
the cost of its supremum norm. No cancellation between velocity
fibers was used.

The spatial birth measure is
`B_X(ds,dx)=kappa m_s^tot(dx)ds`. Define its single-flight spatial
operator by

    (bar K_h^T phi)(s,x)
       =int r_b(v)(K_h^T phi)(s,x,v)dv.              (IBR17)

Since the sign of `K_h^T chi_R-chi_R` is fixed by the binary value
at the birth point, averaging in `v` preserves the equality of its
absolute value with the averaged absolute difference. Hence the
same bound holds in `L^1(B_X)` for `bar K_h^T`.

All statements keep the changing physical time in `phi(t,x)` and
in both record measures. They do not erase time by projecting only
onto the endpoint position. For example, if `theta<1/4`, the same
explicit estimate also makes the difference divided by `h^2` tend
to zero. Interpreting that as a differential generator limit would
require further compactness and trace estimates; none is inferred
solely from IBR15.

## 5. The precise communication question

Exponential random age provides a different object from a fixed
terminal projected law: its exact outgoing prior matches the alive
occupation, and IBR15 retains both birth and arrival times. A generic
terminal-density assertion is not used. Nor does a time-erased
crossing measure control the time-dependent `chi_R` in IBR13.

The remaining question is whether the actual source inflow structure,
the product receiver, and the separately paid native transport force
an obstruction to the almost invariance IBR15 for two balanced
spatial birth colors. A lower communication estimate must use those
actual premises and a compatible time scale.

The one-flight kernel is close to the identity when `h` is small.
Balanced birth masses alone cannot supply a scale-independent
communication bound. For example, if birth positions are a fixed
distance from a static separating hyperplane and birth velocities
are bounded, the stable upper maximal estimate bounds the chance
of crossing before exponential death by
`C h^(sigma+1)+exp(-c/h)`: at age `u` below a fixed threshold,
crossing requires a velocity increment of order `1/u`, whose
probability is `O(u^(sigma+1))`; then integrate the exponential age.
This observation does not implement the complete native source law,
but it rules out inferring a uniform one-flight overlap merely from
tag balance and the product receiver.

Likewise, iterating `bar K_h^T` would perform a fresh product-velocity
reset at each step. Such a new reset chain is not the original law
unless each reset is realized and paid by its actual source history.
No unproved stationary or invariant birth measure is introduced here.

The exact new object is therefore a common time-retaining actual
resolvent, a pure spatial immutable birth bit, and its quantitative
almost invariance with an observation-stable native error. The
unrestricted target remains unresolved.

## Frozen dependencies

- HSA v2, `hidden_first_source_age_resolvent_and_exact_faces.md`, blob
  `f217602b466765f49bdaad921292c9c1f033e22b`.
- EBT, `exponential_source_posterior_receiving_trace.md`, blob
  `1dd8b14c7c326386d61b02519ead8a9cdb0bb2b7`.
- EAE, `exponential_age_observed_entropy_and_birth_square.md`, blob
  `fcf4498fe632050a10d1211475ba115b0be10b3e`, especially the binary
  observation-stable loss estimate and the retained copied-prior gap.
- SAD v3, `selected_actual_age_binary_spatial_decoder.md`, blob
  `e4a51c7f736f7bc47cd2fd042d2a0b1da3b7f3a9`.
- TFV, `transported_fixed_velocity_observation_and_native_fine_face.md`,
  blob `68c81526cb857e6d7cbc8a123e24260e9ea595f0`.
