# Guarded receivers and original energy on the full operational clock

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **GAR35**.
Status: **proved compensation corollaries; independent audit requested**.

TAR35 pays one fixed far-velocity receiving ball by the full terminal
height. The same actual exit accounting gives two further estimates:
a complete bounded-tail receiving average, and an original-field jump
energy bound above a shrinking mark cutoff on the ENTIRE operational
clock. Neither estimate needs auxiliary observation quadrature.

## 1. Literal guarded law

Use the finite HSC/NHC law and conventions of TAR35,
`communication_full_exit_height_operational_receivers.md`, exact
`2f43706812ae8805c856dad27914eac436af7321`. In addition to its full
actual velocity jump compensator

    a_u(w)|w|^(-d-sigma) dw du,
    0<lambda_*<=a_u(w)<=Lambda_*,                           (GA1)

retain the original outer guards. At every preterminal operational
source,

    |V_(u-)|<2R,             0<=F(t_u,X_u,V_(u-))<H.          (GA2)

Any velocity receiver for which |v'|>=2R OR F(t_u,X_u,v')>=H terminates
the ENTIRE law. Additional honest exits are allowed. Write tau for
the true terminal operational time and assume

    E F(t_tau,X_tau,V_tau)<=K,        E tau=M<infinity.        (GA3)

The reward in GA3 is the complete nonnegative original F at the true
receiver. Let mu be the actual continuous operational phase occupation
and m its literal calendar-time/position projection. In particular
m(Q)=M, and paused calendar-time atoms are included.

These premises hold for the HSC outer auxiliary guard and the stronger
inner physical guard. They also hold for DAH with its added continuous
drifts: the arguments below use the jump compensator and true exits,
not a drift identity. The current row in GA1 need not equal the original
PDE row.

## 2. Complete bounded-tail receiving averages

Let psi be a prescribed nonnegative probability density satisfying

    psi(v')<=C_psi (1+|v'|)^(-d-sigma).                     (GA4)

For every live |v|<2R,

    psi(v') <= C_(R,psi) |v'-v|^(-d-sigma),
    C_(R,psi)=C_psi(1+2R)^(d+sigma).                       (GA5)

Indeed |v'-v|<=(1+2R)(1+|v'|). A harmless enlargement covers equality
at zero distance, where the stable kernel is infinite.

At each actual base (t,x) split receivers into

    D_(t,x)={|v'|<2R and F(t,x,v')<H}

and its complement. On D the original receiving height is at most H.
A jump into D^c is a true terminal jump, and there can be at most one.
Thus nonnegative killed compensation, INCLUDING the terminal jump,
gives

    E int_0^tau int_(D_(t_u,X_u)^c)
       F(t_u,X_u,v') a_u(v'-V_(u-))
                         |v'-V_(u-)|^(-d-sigma) dv' du
       <= E F(true terminal)<=K.                           (GA6)

The receiver set is predictable because the original F is fixed and
t,X are continuous. Truncate the nonnegative reward before passing
to the full unbounded terminal height.

Combining GA5--GA6 with the live receiving bound yields

    int m(dt,dx) int psi(v') F(t,x,v') dv'
       <=H M+[C_(R,psi)/lambda_*] K.                       (GA7)

Unlike TAR's far-ball estimate, this bound includes velocities inside
the source guard as well. The additional H M term pays the receivers
that remain inside the original height guard. It is independent of
the physical mesh and auxiliary observation length.

GA7 can be used to define a NEW receiving source m(dt,dx)psi(v')dv'
with a bounded first original-height moment. It does not identify that
source with an arbitrary continuation of the stopped parent law.

## 3. Direct full-clock annular energy of the ORIGINAL feature

Fix a>0 and put G=exp(-a F), using the complete original receiving F.
Let A be any Borel mark set with

    nu(A)=int_A |w|^(-d-sigma)dw<infinity.

At a live source, F<H. If the receiving point belongs to D_(t,x),
then both original heights lie in [0,H], and

    |G(v+w)-G(v)|^2<=a^2 H^2.

For an exiting receiver, nonnegativity of its true original height and
(1-exp(-z))^2<=z for z>=0 give

    |G(v+w)-G(v)|^2
       <=2(1-G(v))^2+2(1-G(v+w))^2
       <=2a^2 H^2+2a F(v+w).

Consequently the actual-row energy on the ENTIRE operational measure
satisfies

    E int_0^tau int_A |G(t_u,X_u,V_(u-)+w)-G(t_u,X_u,V_(u-))|^2
                          a_u(w)|w|^(-d-sigma) dw du
       <=2 Lambda_* a^2 H^2 nu(A) M+2a K.                 (GA8)

The exiting term is paid by the same actual terminal-jump identity
GA6. An exit outside A only lowers the left-side terminal reward.
No contact identity or PDE source is asserted during auxiliary time.
No terminal receiver is clipped, conditioned away, or replaced by a
cemetery value.

If the original coefficient row k at every live source has upper bound
Lambda and the actual row has lower bound lambda_*, then pointwise
k/a_u<=Lambda/lambda_*. Therefore the ORIGINAL-row energy obeys

    int mu int_A |G(z+w)-G(z)|^2 k(z,w)nu(dw)
       <=(Lambda/lambda_*)
                [2Lambda_* a^2 H^2 nu(A)M+2aK].             (GA9)

This comparison keeps the original field at the actual hybrid source
and every original receiver. It changes only the bounded density of
the jump compensator; there is no source/receiver symmetry assumption.

## 4. A shrinking inner radius with all outer tails retained

For A={|w|>=epsilon}, its stable mass is C_(d,sigma)epsilon^(-sigma).
Thus GA9 retains the ENTIRE outer tail and gives

    int mu Gamma_k^(|w|>=epsilon)(G)
       <=C[a^2 H^2 M epsilon^(-sigma)+aK].                 (GA10)

For the native G=exp(-alpha F/2), take a=alpha/2. At fixed source and
height guards, and with uniformly bounded K,M, one may choose

    epsilon=alpha^beta,        0<beta<2/sigma,

and obtain

    int mu Gamma_k^(|w|>=alpha^beta)(G)
       <=C[alpha^(2-beta sigma) H^2 M+alpha K] ->0.        (GA11)

The estimate holds at each literal finite law whenever its complete
original height ledger holds. Its constants contain no classical
modulus of G. The usual fixed-alpha classical/finite-stage passage
therefore precedes the native limit without an extra observation
quadrature requirement.

## 5. Exact limitations

The region |w|<alpha^beta is not controlled by GA11. Its stable mass
is infinite, and uniform closeness of two bounded fields does not
bound their full tiny-mark Dirichlet energy. The smooth native field
may have much finer receiving oscillations. No such energy estimate
is asserted here.

GA7 is an averaged receiving-source bound, not a pointwise receiving
trace at a chosen spatial meeting time. GA8--GA11 concern the exact
continuous operational occupation, not an arbitrary list of contact
endpoints. They are compatible with CHK's common killed policy and
with the existing spatial-purity conclusions; they do not yield a
positive overlap or close the target theorem.
