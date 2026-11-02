# Conditional linear crossing potential with its exact logarithmic source cost

Date: 2026-11-02. Author: `/root/lower_activity`.
Status: complete conditional extension of BLT/LPC; independent audit
requested. It excludes the joint-origin source and does not prove
ordinary-source domination of the crossing measure.

## CLP1. Statement

Use either the AAP/BLT near-constant row class at 0<sigma<2 or the
strict-contrast SCL class at 0<sigma<1. Local small-mark versions are
allowed, with a global stable upper bound. Let D'=Y be the actual
scalar pair process at a fixed spatial level, and let S be a stopping
source time with a fixed available future horizon H. Set k=1+sigma,

    s_0=|Y_S|+(b|D_S|)^(1/k),
    G_0=1+|Y_S|^q'+|D_S|^(q'/k)+log^-(s_0),        (CLP1)

where 0<q'<min(1,sigma) is fixed and b is the appropriate barrier
scale. On the event s_0>0,

    E[number of all meetings D=0 in [S,S+H] | F_S]
                                              <=C_H G_0. (CLP2)

A meeting at the initial time is counted by its outgoing side if
D_S=0 and Y_S!=0. In particular, for |Y_S|<=B and D_S=0,

    E[number of meetings | F_S]
                             <=C_(H,B)(1+log^-(|Y_S|)). (CLP3)

The process has no joint-origin hit after this nonzero source. The
same statement holds for the fixed projections in PLT. Constants
retain the class's contrast and structural dependence. No bound is
asserted at D_S=Y_S=0; the logarithm correctly diverges there.

## CLP2. The local-floor error is integrable right after the source

The only additional issue beyond global AAP positivity is BLT's
local-floor error, whose renormalized bound is

    C[1+|Y_t|^q'+|D_t|^(q'/k)+log^-(|D_t-c|)],     (CLP4)

including arbitrary deterministic D-mollifier shifts c. CPC's
small-mark conditional spatial projection estimate, applied after
the stopping source, gives for 0<u<=h_*

    sup_c P(|D_(S+u)-c|<=r | F_S)
          <=min(1,C [r/u^(1+1/sigma)]^beta).        (CLP5)

This is the actual conditional law, with no initial-state restriction.
The pair process itself has the required even small-mark row, so
the argument does not require conditioning its two futures to remain
independent. CPC's proof supplies stopping-source versions through
its uniform conditional escape and upper-tail estimates, as in PTC.

Layer cake in CLP5 yields, uniformly in c,

    E[log^-(|D_(S+u)-c|) | F_S]
                   <=C+C log_+(1/u).              (CLP6)

For longer elapsed times, use the last available h_* interval and
condition at its left endpoint; the same bound becomes a constant.
Since integral_0^H log_+(1/u)du is finite, the expected time integral
of CLP4 is bounded by C_H times the nonlogarithmic terms in G_0.
The upper-row maximal sub-stable moment estimate pays the other
terms directly from the source state.

This is stronger than simply asking for a deterministic positive-time
buffer: the concentration constant may blow up logarithmically at
the source, but that blowup is time-integrable. It remains an actual
compensator/ordinary-time estimate, not a bound at a future crossing
inserted into the jump intensity.

## CLP3. Keep the sharp initial logarithm

For both barrier constructions, choose M_q=M_*/q and write
W_q=U_q-M_*/q. The Gaussian shifted profile (AAP) or centered stable
profile (SCL) gives the sharper pointwise lower bound

    W_q(D,Y)>=M_* log(|Y|+(b|D|)^(1/k))
                  -C[1+|Y|^q'+|D|^(q'/k)]         (CLP7)

away from the joint origin, uniformly in small q. At D=0,Y!=0
the two one-sided odd traces differ by a bounded multiple of |Y|^q;
both satisfy CLP7 with a changed C.

Apply the already paid smooth stopped Ito inequality conditionally
after S, retaining both endpoints and the common constant subtraction.
The positive terminal part is bounded by conditional maximal q'
moments; CLP6 pays the local-floor error. Send the auxiliary velocity
smoothing to zero first when needed. For the D smoothing, take its
width to zero at fixed q. If D_S!=0, sufficiently small widths keep
|D_S-shift| comparable to |D_S|; if D_S=0 but Y_S!=0, the logarithm
is bounded below by log|Y_S| independently of that width. Thus the
initial endpoint tends to a finite trace satisfying CLP7.

The conditional estimate can be implemented along countable
regularization sequences, then on increasing events where s_0 is
bounded away from zero and source moments are bounded. This avoids
any need for an unsupported conditional version at a counterfactual
state or for a test chosen using future information.

The outgoing-segment Fatou argument therefore proves, for every
small q>0,

    E[sum_(right and left meetings) |Y_tau|^q | F_S]
                                                   <=C_H G_0, (CLP8)

with one constant independent of q. Nonnegative conditional Fatou as
q->0 gives the finite conditional count of transverse meetings.

## CLP4. Conditional polarity and exclusion of tangencies

LPC's optional near-origin stopping proof uses only a lower bound on
the initial renormalized potential, upper endpoint moments, and the
expected local-floor error. CLP6--7 supply all three after S. Hence,
for sufficiently small epsilon relative to s_0,

    P(inf_(S<=t<=S+H)[|Y_t|+(b|D_t|)^(1/k)]<=epsilon
                                          | F_S)
                            <=C_H G_0/log(1/epsilon). (CLP9)

The same finite-dimensional smoothing choice as LPC3 makes the stopped
endpoint negative; no new limit through the D interface is used.
Letting epsilon->0 excludes any future joint-origin hit on s_0>0.

For positive elapsed times, CLP5 gives conditional non-atomicity of D.
The ordinary annular jump compensator therefore excludes any velocity
jump at D=0 after S. As in LPC4, every zero then has equal nonzero
left and right velocity and is transverse. Thus the count in CLP8
is the count of ALL meetings, proving CLP2. The incoming source
itself was treated by its stated outgoing convention.

## CLP5. What this changes and what it leaves open

This makes the source cost of the linear crossing potential explicit:
small nonzero crossing velocity costs only its negative logarithm.
It strengthens the earlier C/q conditional power potentials and the
ordinary buffered BLT count. It may be used in future receiver or
stopping arguments with this exact source weight.

It does not bound a Borel current-source restriction by its ordinary
occupation. In particular a source measure concentrated on arbitrarily
small crossing velocities may still have an unpaid logarithmic moment.
Nor does a finite conditional crossing count transfer an ordinary
Borel graph identity to the actual crossing velocities. Those remain
separate obligations.
