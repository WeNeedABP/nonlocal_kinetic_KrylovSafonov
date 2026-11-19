# First-record decoder payment and the receiving-velocity distinction

Date: 2026-11-18 UTC. Author: `/root/communication`.
Identifier: **PRD31**, version 1.
Status: exact first-point consequence and kinematic distinction.
No new common-time or material-trace estimate is claimed.

Use PRM31 v2, blob `ac2aca0e6498f2f6b51f8ab2f83a818033e9d80f`,
with its FGP finite-grid actual law and its honest live-source
conditions. The following observation prevents interpreting the
candidate-height cost B/m as a universal cost for every record
observable. The exact positive rate cancellation already underlies
RTB31 v1, `1d6941e6cf4c455ff34e16eb791e6a6266a8f81c`; here it is
checked on the new frozen-offset auxiliary phases.

## 1. A velocity-independent decoder pays only the tag rate

Let g(t,y) be any measurable [0,1]-valued spatial decoder, and define
the actual ordinary-time error on the same prequiet first-tag gate by

    E_i=E_i integral_s^(s+h)
          1_(selected,live,prequiet,no earlier tag)
                              |g(t,Y_t)-i|dt.           (PRD1)

At an actual center velocity mark, the frozen-offset auxiliary
position Y does not jump. A deterministic grid time has zero chance
of coinciding with the actual first tag. Thus the literal receiving
decoder value equals the prejump value used in (PRD1).

The channel has fixed total landing rate k_tag. First-point
compensation and the own-record retention probability at most one
give the exact estimate

    integral |g(theta_i,Y_(theta_i-))-i|dPi_i
                                         <=k_tag E_i. (PRD2)

Since m=(3/16)r h k_tag,

    (1/m)integral |g(theta_i,Y_(theta_i-))-i|dPi_i
                                        <=16 E_i/(3rh). (PRD3)

The right side has no growing factor C_*^sigma from the remote
receiving speed. This is an unnormalized positive first-point
calculation on the actual law, not a future-conditioned process.

In a native application, a fixed bounded-velocity raw decoder has
the standard receiving comparison on a fixed sender compact:

    |g(t,Y)-i|<=C alpha[1+h_i(t,Y,V)+A_(h_i)(t,Y,V)].    (PRD4)

When this original native comparison is supplied, FGP's own full
curvature and height budgets pay E_i by C alpha times the appropriate
finite source budget. An analytical sender-height cap may be used
with its explicit ordinary-time remainder; it is not inserted as
an extra unpriced tag selection. For example Q<=H and the ordinary
H moment control the measure of a bounded-height failure, while
all constants for (PRD4) are fixed before the native limit.

For clarity, the elementary receiving step behind (PRD4) uses only
nonnegativity: `h(V+w)<= (delta_w^2 h)_+ +2h(V)`.
Integrating over a FIXED bounded receiving-velocity interval converts
its bounded Lebesgue density to the stable kernel at a fixed compact
sender. Its constant is independent of the later chosen remote tag
velocity because that decoder interval has not moved.

## 2. Why this observable does not follow the matched fast characteristic

The common DRS label gives exactly

    X_1-X_0=c(theta_1-theta_0).

Write Delta t=theta_1-theta_0 and the two frozen offsets as a_i,d_i,
so Y_i=X_i-(theta_i-T_*)d_i-a_i. Comparing the original field at
the SAME velocity u in the bounded decoder interval yields the
exact kinetic spatial increment

    Y_1-Y_0-u Delta t
       =(c-u)Delta t
            -[(theta_1-T_*)d_1-(theta_0-T_*)d_0]
            -(a_1-a_0).                                (PRD5)

PRM's favorable metric budget makes the final two terms arbitrarily
small by choosing b large and delta small. It does not remove the
first term. With the DRS receiving speed c of order ell^(-1) and
an actual receipt lag of order ell, `(c-u)Delta t` can have order
one. A small physical lag alone therefore supplies no small
kinetic displacement for the bounded-velocity raw average.

The literal candidate receivers instead have velocities
`v_i'=c-d_i`. Their focused intercepts satisfy PRM17 and remove
that large transport term. The own FIELD HEIGHT at those high
receivers, however, is controlled by the separate stopped budget
`integral h_candidate dPi_i<=B_i`, with its normalized cost B_i/m.
This is the cost retained in PRM's sharp characteristic comparison.

Moving the raw decoder's receiving interval to velocities near c
does not preserve (PRD4)'s fixed constant: comparison of its receiving
density with the original stable kernel at a bounded sender then
retains the large-distance factor. This note does not optimize that
different comparison or assert that B_i/m is its sharp lower cost.

## 3. Exact remaining distinction

The rate cancellation (PRD3) is real and can be used for raw spatial
endpoint bridges, as in RTB. The high-speed characteristic matching
is also real. They concern different velocity observables. A proof
using both still needs an actual material-trace or receiving-transfer
estimate that pays the term in (PRD5), or directly improves the
high-receiver deficit with its real clock. Neither a small lag nor
the favorable metric normalization by itself supplies that step.
