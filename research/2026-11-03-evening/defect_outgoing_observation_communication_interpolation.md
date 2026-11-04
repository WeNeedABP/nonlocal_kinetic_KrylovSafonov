# Outgoing observation ages improve the finite-rate communication exponent

Date: 2026-11-04. Author: `/root/defect`.
Status: complete auxiliary corollary; independent audit requested.
Abbreviation: OAI.

This extends OJC's final quiet interval to the outgoing position
`Y_h=X_T+h V_T`. The one-jump component has the precise interpolating
mass `c s(h+s)^sigma`, where s is the quiet interval length. Thus a
fixed positive outgoing age gives a finite-rate communication bound
of order `(1+M)^(-1)` for these readouts, in every dimension. No
buffered-profile fidelity or source estimate is inferred from it.

## OAI1. Actual additive observation kernel

Retain OJC's deterministic additive row bounds `[l,u]`, compact initial
phase set, and `0<=h<=H` with H fixed. For `0<s<=s_0` there is a fixed
spatial ball D such that

\[
 \operatorname{Law}_z(X_s+h V_s)(dy)
                  \ge c s(h+s)^\sigma1_D(y)dy,         \tag{OAI1}
\]

uniformly in h, s, the initial phase, and the deterministic multiplier.

For a complete direct check, split the independent constant channel
`(l/2)nu` on an annulus of mark radius comparable with `A/(h+s)`,
where A is fixed large compared with the initial compact set and H.
The remaining additive velocity process satisfies

\[
 P\left(\sup_{t\le s}|R_v(t)|>1/(h+s)\right)
                          \le C s(h+s)^\sigma.         \tag{OAI2}
\]

For uniformly small s the complementary event has probability at
least 1/2 and gives `|R_x+h R_v|<=1`. Conditional on that independent
remainder and exactly one selected jump at time
`theta in [s/4,s/2]`,

\[
 Y_h=x_0+(s+h)v_0+R_x+h R_v+(s+h-\theta)w.          \tag{OAI3}
\]

Take D around a fixed distant point A e_1. For each point of D the
inverse mark lies in the selected annulus, uniformly in the retained
remainder and initial phase. Its nu density is at least
`c(h+s)^(d+sigma)` and the inverse spatial Jacobian is at least
`c(h+s)^(-d)`. Integrating theta over a length comparable with s
gives the density in OAI1. The no-other-selected-jump factor is
`exp[-C s(h+s)^sigma]`, uniformly positive. This proves the full
common-submeasure assertion rather than only a probability of
reaching the target ball.

## OAI2. Final quiet interval of a common-feedback law

Under OJC10's actual finite-rate common-feedback law, keep its compact
initial phases, balanced immutable tags and a fixed positive terminal
time interval. Upper-stable moments put each actual tag-conditioned
phase law at the start of a final short interval in one compact set
with probability at least 3/4. Use

\[
                         s=c_0/(1+M),                 \tag{OAI4}
\]

where c_0 is sufficiently small for OAI1 and the terminal buffer.
The event of no POTENTIAL finite-row proposal during that interval
has conditional probability `exp(-Ms)>=exp(-c_0)`, independent of
the prefix and baseline increments. On that event OAI1 applies.
Consequently the two actual outgoing-position endpoint laws have
a common component of mass at least

\[
 \boxed{\quad
 c(1+M)^{-1}\big[h+(1+M)^{-1}\big]^\sigma.
 \quad}                                                \tag{OAI5}
\]

In particular every common Borel readout F in [0,1] obeys

\[
 E|F(X_T+h V_T)-I|
       \ge c(1+M)^{-1}\big[h+(1+M)^{-1}\big]^\sigma.
                                                        \tag{OAI6}
\]

The two limiting regimes are explicit. For h=0 this is OJC's
`(1+M)^(-(1+sigma))` spatial bound. For `h>=h_*>0` fixed it is
`c h_*^sigma(1+M)^(-1)`. Intermediate outgoing ages retain the full
interpolation in OAI5. The common measure lies in the outgoing
observation coordinate, not in full phase space.

The short additive component has the matching generic upper order.
For starts `X_0=+e_1` and `X_0=-e_1`, with `V_0=0`, crossing the
separating observation hyperplane requires
`sup_(t<=s)|V_t|>=1/(h+s)`. The upper stable maximal estimate gives
probability at most `C s(h+s)^sigma`. Thus OAI1 has the optimal
short-time order under these generic assumptions. No optimality of
the macroscopic M-dependent lower bound is claimed.

## OAI3. The buffered comparison scope

For a deterministic additive backward continuation of a spatial test,
the buffered terminal profile has the form

\[
                       u(t,x,v)=p_t(x+(τ-t)v).

\]

At a fixed buffered time `T<tau`, it is therefore an OAI readout
with h=tau-T. If a CFB or JMT argument has independently paid its
wrong-tag mean on the relevant common law, OAI6 supplies the stronger
communication lower bound. For SOC's rate `M_r<=C r^(-sigma)` and
fixed h>0, that bound is `c_h r^sigma`.

All source and fidelity obligations remain on their stated actual
laws. In particular, an arbitrary buffered additive profile need not
have small drift along the common-feedback law. HOC's short-future
comparison also has a nonzero fixed-observation risk after alpha tends
to zero at a fixed observation width. Neither fact is removed by
OAI's improved geometric component.

Provenance: OJC `defect_one_jump_common_feedback_spatial_overlap.md`,
frozen `666f7db8ca258d4d48e317c5272a918585fd1b8a`, contains the h=0
case and the final quiet potential-clock construction. OAI repeats
the exact jump map with its outgoing age; it assumes no unproved
propagation of spatial overlap through subsequent dynamics. The exact
unrestricted target remains unresolved.
