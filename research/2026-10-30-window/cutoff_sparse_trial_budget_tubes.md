# Quantitative hyperplane tubes from an arbitrary sparse trial sequence

Date: 2026-10-30.
Sparse future-block extension: /root/fixed_cutoff.
Residue-class recovery of the original quarter-ratio convention: /root.
Status: complete auxiliary candidate; independent audit requested.

This quantifies SHP's original discrete scale criterion. It requires
neither a continuous interpolating scale function nor a concave modulus.
The probability is bounded by an exponential in the total available
trial intensity above the tube width. A numeric power of that width
requires additional information about the frequency of the good scales.

## STB1. Exact statement

Use an actual conservative kinetic law in SHP1/RFT1, in any dimension
and for any 0<sigma<2. Retain arbitrary past-dependent predictable
increment-even stable rows between fixed lambda and Lambda, zero
symmetric-truncation drift, no continuous velocity martingale, and
optional uncompensated receiving resets of total predictable rate at
most a fixed Q. No initial moment or Markov property is required.

Fix deterministic terminal time t, terminal velocity bound B, compact
spatial carrier E, continuous unit normal n on E and center c on E.
Let Omega_B be their combined restricted modulus as in SHP1. Suppose
deterministic sequences h_j,R_j decrease to zero and satisfy

    h_0<t,             h_(j+1)<=h_j/4,
    q_j=h_j R_j^(-sigma)<=q_0,
    Omega_B(2h_jR_j)<=R_j/8.                         (STB1.1)

All q_j are positive. Here q_0 is a sufficiently small structural
trial threshold. Define the finite prefix budget

    S_epsilon=sum_(j:R_j>=4epsilon) q_j.             (STB1.2)

Then there are c>0 structural and C<infinity such that

    P(X_t in E, |V_t|<=B,
                    |n(X_t).V_t-c(X_t)|<=epsilon)
          <= C exp(-c S_epsilon).                   (STB1.3)

For Q=0 no reset-related initial discard is needed and C can be one
with the structural conventions used below. For Q>0, C pays the finite
initial prefix before Q R_j^sigma becomes sufficiently small. It can
depend on Q and that prescribed prefix, but not on epsilon or the law.
Other fixed finite initial discards can be paid in the same way.

In particular, if sum_j q_j=infinity, then the exact hyperplane event
has probability zero. This recovers SHP's qualitative sequence theorem
and supplies its actual finite-width modulus. No regularity between
the listed good scales is required.

## STB2. Future-block recurrence with nonconstant scale ratios

First assume h_(j+1)<=theta_0 h_j, where theta_0 is the fixed structural
ratio chosen small enough in RFT4, and that

    Q R_0^sigma<=c_0/4.                             (STB2.1)

At trial j use SHP's local reference and signed midpoint jump on
[t-h_j,t-h_(j+1)]. Its success probability, conditionally on the
history at t-h_j, is at least c_*q_j. The midpoint window lies inside
this annulus since theta_0<=1/16. The reference is selected only on E;
if none exists, successful terminal position inclusion already fails.

Partition the remaining future into the actual later annuli

    I_(j,k)=[t-h_(j+k+1),t-h_(j+k+2)],       k>=0.

Their lengths are at most h_j theta_0^(k+1), even though their ratios
need not be equal. Use thresholds delta R_j w_k with

    w_k=(1-theta_0^(1/(2sigma)))theta_0^(k/(2sigma)),
    sum_k w_k=1,                 delta=1/100.

If every later annular velocity oscillation is below its threshold,
the total remaining excursion is at most delta R_j. Cadlag paths and
absence of a jump at the deterministic terminal time include the final
endpoint. SHP's geometric gap then excludes a tube of width epsilon
whenever R_j>=4epsilon.

The stable maximal estimate on each annulus and the probability of any
extra reset give, conditionally at its left endpoint,

    P(D_(j,k) | F_(t-h_(j+k+1)))
       <=K q_j theta_0^(1+k/2).                     (STB2.2)

Here Qh_j/q_j=Q R_j^sigma is bounded by (STB2.1), since R_j is
nonincreasing. This is the only comparison between reset rate and
trial scale. No comparison between R_(j+k+1) and R_j is needed for
the maximal estimate.

Each bad-block event is measurable at t-h_(j+k+2). Therefore the
retained-history conditional argument of RFT3 gives exactly

    F_j <= (1-a_j)U_(j+1)
        +a_j sum_(k>=0)K q_j theta_0^(1+k/2)U_(j+k+2),
    a_j>=c_*q_j.                                   (STB2.3)

F_j denotes the conditional tube probability, and the deterministic
U_l are induction bounds for every later admissible continuation.
No equality of law kernels or Markov property is involved.

Let N be the first index with R_N<4epsilon. The same barrier

    U_j=exp[-a_* sum_(l=j)^(N-1)q_l],       j<N,
    U_j=1,                                j>=N,
    a_*=c_*/8,

closes finite backward induction. Indeed
U_(j+1)/U_j=exp(a_*q_j), every later ratio is at most
exp[a_*q_0(k+2)], and the normalized future series is at most 1/2 by
the same fixed theta_0 choice as RFT4. The resulting coefficient is
at most 1-c_*q_j/4. Consequently

    P(G_epsilon)<=exp[-a_* sum_(j=0)^(N-1)q_j].       (STB2.4)

Thus the argument needs only an upper bound on successive time ratios;
the equal-ratio lattice was used in RFT to compare a discrete sum with
a continuous integral, not for this probabilistic recurrence.

## STB3. Recover the original h_(j+1)<=h_j/4 convention

Choose one structural integer K_0>=1 with 4^(-K_0)<=theta_0. For the
finite prefix R_j>=4epsilon, partition its indices into residue classes
modulo K_0. At least one class has total q_j at least S_epsilon/K_0.
Choose such a class deterministically from the scale sequence and
epsilon, and retain its full infinite subsequence.

The retained time ratios are at most 4^(-K_0)<=theta_0. Its R_j still
decrease to zero and all original geometric inequalities remain true.
The finite retained prefix is exactly the selected indices above the
epsilon threshold. Apply STB2 on this subsequence, starting at its first
time, and integrate the conditional past-history bound. This gives

    P(G_epsilon)<=exp[-(a_*/K_0)S_epsilon].            (STB3.1)

If resets are present, first discard j<J_0 so that
Q R_(J_0)^sigma<=c_0/4. Such J_0 exists. Apply the residue argument to
the remaining tail. Its budget is at least
S_epsilon-S_initial, where S_initial=sum_(j<J_0)q_j is fixed and finite.
Thus (STB1.3) holds with

    c=a_*/K_0,       C=exp(c S_initial).              (STB3.2)

When there is no retained tail index at a larger width, the same
inequality follows from the trivial probability bound and
S_epsilon<=S_initial. No empty-trial exception is concealed.

## STB4. Sparse-critical examples and the absence of a universal width rate

Suppose radii r_j decrease to zero with

    Omega_B(r_j)<=H r_j^(1/(1+sigma)).

Choose a sufficiently large fixed A and put

    R_j=A r_j^(1/(1+sigma)),
    h_j=r_j/(4R_j),
    q_j=1/[4A^(1+sigma)].                            (STB4.1)

A subsequence makes h_(j+1)<=h_j/4. STB then yields

    P(G_epsilon)<=C exp[-c q N_epsilon],
    N_epsilon=#{j:A r_j^(1/(1+sigma))>=4epsilon}.     (STB4.2)

The count depends on the actual selected good scales. If their density
in logarithmic radius is bounded below, this gives a positive power of
epsilon. If gaps are arbitrarily large, N_epsilon can grow arbitrarily
slowly, and no universal numeric power or logarithmic rate is inferred.
The theorem preserves this distinction rather than inserting a modulus
between the prescribed radii.

Bounded partial Borel carriers extend to their compact closures as in
SHP7, with a fixed radius adjustment. Apply the fixed-time estimate
separately before integrating arbitrary Borel time-dependent geometric
data. Uniform quantitative statements require uniform prefix budgets
and any reset-discard constants. No joint measurability of a selected
residue class is required for a pointwise deterministic-time bound.

## Inheritance and remaining mathematical obligation

The actual trial and varying-normal partial-carrier proof are SHP,
cutoff_sparse_hyperplane_exclusion_all_dimensions.md,
11169960ee326f45097f1dff5d8167f3aad8ee2a. The future-block conditional
recurrence and variable-intensity barrier are RFT,
cutoff_recursive_osgood_hyperplane_tubes.md,
1fbac54d53cbebf209b6cfb4a10830b68067d2d5, and CHP,
cutoff_critical_hyperplane_power_tubes.md,
d885a1eb4c01ea6e3e50e361d8bba15be051d3f6. Their independent combined
audit is scalar_audit_recursive_hyperplane_tubes.md,
0f607aad7481dd51593522c55a9d2a655570bbe9.

The new point here is that the full original sparse sequence itself
has an exponential finite-width budget, without a continuous Osgood
interpolation. The geometric premise is still additional. No admissible
cover of arbitrary PSH normal fields, full stable source trace,
unrestricted Holder proof, or counterexample to the exact target is
claimed.
