# DCP36 — A bounded diagonal receiving clock and one terminal height potential

21 November 2026 UTC. Author: `/root/height_particles`.
**New consequence of the inherited terminal-power theorem; audit requested.**

Fix a terminal time T and one common receiving centre z. A genuine
physical receiving channel at the shrinking velocity scale
r_s=(T-s)^(1/sigma) has a uniformly bounded conditional total count,
although its pointwise rate bound is proportional to 1/(T-s).
The sender-distance factor is essential. Consequently TRP36 can
use ONE terminal receiving-height potential over the whole strip,
without resetting that potential at every observation scale.

This is a bounded conditional clock, not a claim that its supremum
tends to zero on short terminal intervals. It supplies no normalized
posterior source mass and no spatial communication theorem by itself.

## 1. Exact original-law input and inherited terminal power

Use an existing conservative actual kinetic law on [a,T]. Its
velocity V is finite cadlag, has no continuous martingale part,
has zero symmetric-truncation drift, and has predictable full row

    k_s(w)|w|^(-d-sigma)dw ds,
    k_s(w)=k_s(-w),       lambda<=k_s<=Lambda.          (D1)

The row may depend on the entire original phase/history. It is
not frozen, replaced, or continued after a true legal exit.

TPD26 proves that there are structural C and
0<beta<min(1,sigma), such that for every honest start S and every
available elapsed duration tau>0,

    P(|V_(S+tau)-z|<=R | F_S)
       <=min(1,C(R/tau^(1/sigma))^beta).              (D2)

Here z may be F_S-measurable and is then fixed after S. Constants
absorb the fixed Lambda time normalization. The horizon/duration
may be declared at S; it is not selected from the later path.
For the main construction below T and z are fixed deterministic
parameters, so the stopping-start conditional application has no
anticipating terminal choice.

This positive terminal power is inherited, not a new claim here.
The exact source and its independent audit were read completely:

* `../../2026-11-16-evening-continuation/notes/root_explicit_actual_terminal_power_and_near_constant_dimension.md`,
  blob `6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630`.
* `../../2026-11-16-evening-continuation/audits/fourier_audit_explicit_actual_terminal_power.md`,
  blob `721f8252bd7cdc40aab6b7a7a0fb32ac1fce6b46`.

Their bounded self-similar Student supersolution is applied directly
to the actual jump formula. Thus D2 needs no Markov property,
transition density, coefficient regularity, or entrance moment.
The earlier CPC/PTC power-concentration sources already had a
qualitative positive exponent. TPD supplies a fully explicit direct
barrier and the stopping-base conditional scope used here.

## 2. From small balls to a soft receiving rate

Put m=d+sigma. For every r>0, D2 and a dyadic annulus decomposition
give

    E[<(V_(S+tau)-z)/r>^(-m) | F_S]
       <=C min(1,(r/tau^(1/sigma))^beta).             (D3)

For completeness, when q=r/tau^(1/sigma)<=1, split into the ball
of radius r and annuli with radii 2^n r. The annular contribution
is at most

    C 2^(-mn) min(1,(2^(n+1)q)^beta).

The sum is bounded by C q^beta because m>beta; beyond 2^n q>=1,
the geometric tail is O(q^m)<=O(q^beta). When q>1 the integrand
is at most one. This proves D3 without a density assertion.

For fixed T and z define, at s<T,

    r_s=(T-s)^(1/sigma),
    j_s^z(v)=c r_s^(-sigma)<(v-z)/r_s>^(-m),          (D4)

where c>0 is a fixed channel amplitude. For every S<T, D3 gives

    E[int_S^T j_s^z(V_(s-))ds | F_S] <= C_diag c,     (D5)

with one structural C_diag independent of S,T,z and the entrance
state. Indeed left limits and values agree ds-almost everywhere,
and the integrand's conditional expectation is bounded by

    Cc/(T-s) min(1,((T-s)/(s-S))^(beta/sigma)).

With u=(s-S)/(T-S), its integral is

    Cc int_0^1 (1-u)^(-1)
                  min(1,((1-u)/u)^gamma)du,
    gamma=beta/sigma in (0,1).                       (D6)

On u<=1/2 the integral is at most log 2. On u>=1/2 it is at most
2^gamma int_(1/2)^1 (1-u)^(gamma-1)du, which is finite. A constant
inside the minimum in D3 only changes C_diag. Conditional Tonelli
justifies the nonnegative integral before any finiteness is known.

For random S this argument is the same conditional bounded-test
argument with T-S known at S, or follows by simple stopping-time
approximation in the inherited actual-law bound. It does not use
a new Markov transition law after S.

## 3. The shrinking channel is a genuine finite marked source

Fix a bounded compactly supported probability density rho_0, with
support in B_R(0), and put

    rho_s^z(u)=r_s^(-d)rho_0((u-z)/r_s).              (D7)

For all u in this support,

    |u-v|<=C_R r_s<(v-z)/r_s>.

Consequently choosing

    c <=lambda C_R^(-d-sigma)/||rho_0||_infinity

ensures the full physical legality

    j_s^z(v)rho_s^z(u)
         <=lambda |u-v|^(-d-sigma).                 (D8)

The diagonal singularity u=v is interpreted in the usual a.e.
mark-density sense. Every original row and its other marks remain
unchanged. At each s<T this is a finite subchannel. D5 gives

    E[N^z_(S,T) | F_S]<=C_diag c,                    (D9)

for its actual selected count. In particular the count on [a,T)
is finite almost surely, despite the nonintegrable crude pointwise
bound c/(T-s). Set the selected rate to zero at T; the original
physical compensator has no atom at that deterministic time.

The same fixed centre z and same rho_s^z are available for two
colour laws. Each law retains its own true original height receiver.
A native comparison still requires every selected receiver to be
in its declared legal receiving carrier. D8 alone supplies no
exterior native trace.

## 4. One bounded terminal receiving-height potential

Let H be the original nonnegative finite cadlag HSP height with
actual source at most A, including its complete optional meaning.
Let phi be increasing, concave, phi(0)=0, 0<w=phi'<=1 and
0<=phi<=L. Define the actual rate

    B_s^z=j_s^z(V_-)w(H_-)
       int rho_s^z(u) E[H_post | F_(s-), physical receiver u]du.
                                                               (D10)

This is the compensator of the ORIGINAL actual receiving height
under the selected channel further thinned by w(H_-). All latent
receiving coordinates and simultaneous height changes are retained.

For S<T, GRC36's exact concavity identity, followed by D9, gives

    E[int_S^T B_s^z ds | F_S]
       <=phi(H_S)+A(T-S)+L C_diag c.                 (D11)

To justify the terminal singular rate, first stop at T-epsilon.
The complete concavity debit is paid once by phi(H_S)+A(T-S),
and the selected count by D9. Let epsilon decrease to zero by
conditional monotone convergence. Bounded-coordinate/Fatou
localization is the same as in GRC; no moment of H_a is required.

Thus C^z=int_a^T B_s^z ds belongs to L1. The actual terminal
potential

    P_t^z=E[int_t^T B_s^z ds | F_t]
         =E[C^z|F_t]-int_a^t B_s^z ds                 (D12)

has a cadlag class-D version and satisfies, simultaneously in
t for each fixed z,

    0<=P_t^z<=phi(H_t)+A(T-t)+L C_diag c
          <=L(1+C_diag c)+A(T-a),
    P_T^z=0,
    dP_t^z=-B_t^z dt+dM_t^z.                        (D13)

The countably many deterministic-time inequalities extend by
cadlag paths, exactly as in audited TRP36. Since C^z is known
from the strict preterminal cost integral, there is no new
unobserved terminal cost atom in D12.

For eta>=0, the new actual height

    Hbar_t^z=H_t+eta P_t^z                           (D14)

is finite, nonnegative, preserves the original native lower trace,
and has source at most A-eta B_t^z. Every true post-potential is
retained in Hbar's physical jump remainder. For decreasing convex
g and nonnegative legal physical test K, its product formula
therefore retains the positive term

    eta[-g'(Hbar_t^z)]K B_t^z.                       (D15)

The original full even row is used for every scalar receiving
conjugate. The selected channel is used only for this positive
source. The native common-velocity source-coupling argument of
TRP36 T11--T13 now applies on the entire fixed terminal strip.
There is no dyadic potential reset or exponential-resolvent cost:
T and z were fixed once, and r_s evolves inside the actual B_s^z.

## 5. The logarithmic reservoir has only a logarithmic height cost

Assume E log(1+H_a)<infinity and use w(h)=1/(1+h). For
D_log=r-1-log r, r=(1+h')/(1+h),

    w(h)h'<=r<=2(D_log+1).

The full logarithmic concavity debit and D9 yield

    E[int_S^T B_log,s^z ds | F_S]
      <=2log(1+H_S)+2A(T-S)+2 C_diag c.               (D16)

The same actual potential construction is therefore legitimate,
with

    P_log,t^z<=2log(1+H_t)+2A(T-t)+2 C_diag c.        (D17)

In particular an entrance height with a finite first moment
supplies the required logarithmic moment. The new height
H+eta P_log^z has the original terminal value and only the
displayed logarithmic correction at earlier times. It is not
claimed that this correction is an original source-free height.

## 6. External output parameters and the unproved current bridge

The common centre z can be a fixed external observation-velocity
parameter. For each such z, D12 is one ordinary adapted process
on the unchanged actual probability space. The bounds are uniform
in z. On the standard canonical path spaces used for HSP one can
take jointly measurable conditional kernels; alternatively,
parameter integration uses conditional expectations at rational
times and their cadlag versions for almost every parameter.
No simultaneous exceptional-set claim for every uncountable z
is required for a Tonelli-integrated observation experiment.

If z is chosen as a component of a fixed output y, the quantity

    f_i(t,y)=E[g(Hbar_i,t^y)K_(T-t)(y-Z_i,t)]          (D18)

is generally NOT a convolution of one output-independent weighted
physical measure. One may apply the actual product identity at
each fixed y, but ordinary convolution differentiation, shifted
posterior identities, and output derivatives of Hbar^y require
their own proofs. The pointwise copy derivative of K is still its
declared original derivative; there is no additional moving-scale
potential face because the family in D12 already uses fixed T.

Also D5 does not give a lower bound for the actual tangent-source
mass under a rare posterior, nor does it identify that mass with
the full normalized Brier risk. These are remaining obligations.
One cannot erase them merely because the diagonal count and the
height potential are now uniformly bounded.

## 7. Provenance, legality, and limitations

This calculation arose while auditing TRP36 and testing its exact
fixed-centre qualification in Section 7.3. Root independently
identified the same clock substitution and the possible use of
an output-indexed family. The new mathematical consequence is
D3--D17, especially the single terminal potential without scale
resets. The positive terminal-ball power itself is archived TPD/PTC.

Additional sources read for comparison were CPC
`lower_activity_clock_conditional_power_concentration.md`,
`02a568f49db741bb2f562391accbba6432551f05`, and CPS
`stable_diagnostic_conditional_phase_small_balls.md`,
`12ed67b3ed4e43c5a92e3f5b16b82964b9036cc3`.
The different archived RKP supersolution `d2e192bdf1acc218c770f314434f07260a7b53a8`
and audit `17b8742ce0d77af2cd44b642c8a2c99999e66867` were also checked;
they pay a physical current by a reference-age face, not this
actual shrinking-channel count.

The receiving-cost input is GRC36,
`particle_general_bounded_reservoir_and_near_critical_rate.md`,
`f71ee2b694cfcf54b79bd6b98f7f640161193829`.
The potential/product/coupling input is audited TRP36 v2,
`direct_terminal_receiver_potential_and_full_native_source.md`,
`19d876c7db0a17efe92ba46e5e345efd0ce9a63a`, with this agent's
scoped audit `cbda69429800de2378b7138f3338932836a859bf`.

All statements above require the original full physical law on
the declared conservative strip. If only a pre-exit native law
is available, a stopped count upper bound alone does not justify
continuing its velocity with a full stable row for D2. A valid
full physical extension with separately retained native exit
terms, or a separately proved stopped conditional estimate, is
required. No such extension is silently supplied here.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
