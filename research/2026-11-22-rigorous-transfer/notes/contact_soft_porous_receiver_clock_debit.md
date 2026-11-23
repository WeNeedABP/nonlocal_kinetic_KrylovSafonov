# Soft receiver constraints and adaptive physical steps in the porosity clock bound

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **SPC35-contact**.
Status: **proved finite-law extension; independent audit requested**.

This note retains the literal receiver-potential debit in POR35 instead
of declaring every receiver-set violation a failure. It also permits
predictable physical step lengths. At the intrinsic scaling
`R_j=Q Delta_j^(1/sigma)`, a calendar-weighted violation budget costs
only Q^sigma times that budget. There is no factor alpha/Delta_j.

Exact input: POR35,
`contact_natural_clock_porosity_receiver_sets.md`,
`5713382591b65edf6e2d4091c7da4d3577ad027c`, independently audited at
`7b2c7e412ad8d4e770197a7ee0cba594a43b28aa`.
The source and audit retain the zero-drift auxiliary premise and the
requirement that a target be selected BEFORE its physical interval.

## 1. Finite predictable experiment

Consider at most N cycles. At the beginning of a live cycle j choose,
using the available past, a positive physical duration Delta_j, a
nonempty closed receiver set E_j, and a gap-potential cap R_j. The
choice and its POR gap potential are assumed Borel measurable. For
each finite experiment assume that the caps R_j have a deterministic
finite upper bound, which may depend on that experiment. Thus every
displayed finite endpoint-potential sum is integrable. This is automatic
in Section 3. In particular the set is not selected using the new
physical endpoint.

Run the exact constant symmetric stable physical reference for the
planned Delta_j, unless a true exit terminates the entire law earlier.
Then allow an arbitrary adapted even stable-comparable, zero-drift
velocity excursion with X and calendar time frozen. Its duration is
counted in U_aux. It either returns or truly terminates the whole law.
Every actual exit receiver is retained.

A return OUTSIDE E_j is now allowed and does not itself stop the law.
The relevant projected forecast coordinate is

    Y_j=(X_out+Delta_j V_out)/Delta_j.                    (S1)

Assume the POR hole condition for E_j through scales
`[r_min,j,R_j]`, with one fixed porosity constant kappa. Define its
scale count n_j by POR P10 using Delta_j. Planned physical durations
do not overrun the calendar horizon T, and on completion C of all
required cycles their sum is exactly T. Write F=C^c for a true failure.
No infinite-cycle or mesh-limit construction is included in this
finite-law statement.

## 2. The unabridged potential ledger

Let A_j be survival to the beginning of cycle j and let B_j be a
nonterminal auxiliary return at that cycle. Define

    G_return=E sum_j 1_(B_j) g_(E_j,R_j)(Y_j).             (S2)

For the first failing cycle j_f, use its own cap R_(j_f). If failure
occurs before any physical cycle, the following failed-potential debit
is zero. The exact ledger is

    E U_aux >= c E sum_j 1_(A_j) Delta_j n_j
                   -C G_return
                   -C E[1_F R_(j_f)^sigma].              (S3)

To reconstruct it, condition at the beginning of each physical interval.
Its target and duration have already been selected. POR P19 and the
uniform physical estimate P11 therefore give conditional credit
`c Delta_j n_j`. On a true physical failure, its virtual uninterrupted
endpoint has payoff at most C R_j^sigma; only the first failure is
charged. On a completed interval it is the actual auxiliary source.

Apply the lower-generator test P9 during that actual auxiliary
excursion. It gives source payoff at most terminal payoff plus C times
duration. A nonterminal receiver contributes exactly its nonnegative
potential in S2. A terminal receiver contributes at most C R_j^sigma,
again on the one first-failure event. Sum these conditional inequalities
to obtain S3. The finite smooth-test limit is the one in POR: all
terminal errors tend to zero at fixed N, with uniformly bounded tests
and the same lower generator bound.

This argument does not use independence of the cycles, does not
condition the actual law on completion, and does not replace a true
receiver by a zero value.

## 3. Calendar-weighted violations at intrinsic cap scale

Now fix Q>A and impose

    R_j=Q Delta_j^(1/sigma),
    r_min,j<=A Delta_j^(1/sigma),                         (S4)

where A is the POR one-jump constant. Every scale count is the same
integer

    n(Q)=1+floor(log(Q/A)/log(4/kappa)).                  (S5)

Define the literal calendar-weighted receiver violation budget

    E_cal=E sum_j 1_(B_j) Delta_j 1_(Y_j notin E_j).       (S6)

Since the gap potential is zero on E_j and at most C R_j^sigma,

    G_return<=C Q^sigma E_cal.                           (S7)

If all planned physical steps are at most delta_max, then S3 implies

    E U_aux >= c T n(Q) P(C)
                   -C Q^sigma E_cal
                   -C Q^sigma delta_max P(F).           (S8)

Indeed, on each completed path the physical credits sum to T n(Q).
All other credits are nonnegative. The first failing cycle has
`R_(j_f)^sigma=Q^sigma Delta_(j_f)<=Q^sigma delta_max`.

Thus the endpoint violation term is Q^sigma E_cal, independent of
the number of physical intervals and of their smallest length.
The exponent is forced by the full stable scaling, not by a quadratic
reset variance.

## 4. Consequence for a family with imperfect return control

Suppose a sequence of these finite experiments has T bounded below,
completion probability bounded below, and uniformly bounded expected
auxiliary clock. If its predictable target geometry satisfies S4 for
some Q tending to infinity while

    Q^sigma E_cal ->0,
    Q^sigma delta_max ->0,                              (S9)

then S8 is a contradiction, since n(Q) grows like log Q.

For example, an independently established bound E_cal<=C alpha is
compatible with taking Q to infinity slowly enough that
`alpha Q^sigma->0`; one can also keep `Q^sigma delta_max->0`.
This remains possible even if every Delta_j is much smaller than alpha.
One must, however, establish the porosity range S4 for those SAME
targets and scales. It is not manufactured by choosing Q afterward.

The word "independently" is essential. TAR/OLC control an error
integrated over the actual operational occupation. They do not, by
themselves, give S6 at selected auxiliary endpoints. A separate
predictable observation, source-paid endpoint, or geometry argument
would have to supply that budget. No occupation-to-endpoint transfer
is asserted here.

The same qualifications as POR apply in higher velocity dimension
after one fixed projection. Auxiliary continuous drifts and targets
chosen from the new endpoint remain outside the theorem. This note
extends the exact clock debit; it does not prove that a hypothetical
native segregating law has the required porous receiver constraints.
