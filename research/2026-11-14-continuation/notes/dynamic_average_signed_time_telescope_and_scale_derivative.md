# A signed time telescope pays the dynamic average uniformly in its age

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **DGS**, version 1.
Status: positive conditional estimates; independent audit requested.
This strengthens DGW's crude inverse-age generator and square bounds.
It still supplies no uniform velocity derivative of the actual evolution.

## 1. Same field, same actual law, and one smoothing parameter

Let F,U and W=F-U be the SAME NGB/NLA fields, before the fixed reward
support T_1. Thus F(t,Z_t) is a bounded nonnegative supermartingale,
U(t,Z_t) a bounded martingale, and W a bounded nonnegative
supermartingale. From every starting (a,z), PSM3 gives

    E_(a,z) int_a^H A_gF(s,Z_s)ds <= C W(a,z).           (DGS1)

Write H_u for either of the following velocity regularizations:

- the exact stable regularization F_u^st of SVS;
- the Student regularization F_l of VSR, parametrized by u=l^sigma.

Restrict u to a fixed finite interval (0,U_*]. Both obey

    |H_u-F|<=C u A_gF,
    |partial_u H_u|<=C A_gF.                            (DGS2)

For the stable family these are SVS15--16 and SVS22. For completeness,
the Student derivative follows directly from

    |partial_l r_l(y)|<=C l^(-1)r_l(y),
    |partial_l r_l(y)|<=C l^(sigma-1)nu(y).

The derivative kernel is even. Centering its numerator at F gives
a term bounded by C l^(sigma-1)A_gF. The quotient correction is
(F-F_l)partial_l g_l/g_l; its absolute value has the same bound
because |partial_l g_l|<=C l^(-1)g_l and
|F-F_l|<=C l^sigma A_gF. Ground comparability on the fixed scale
interval completes the estimate. Multiplication by
dl/du=(1/sigma)l^(1-sigma) proves the second part of DGS2.

For delta>0 and t+delta<=T_1 define the unchanged-law average

    G_(delta,u)(t,z)
      =(1/delta) int_0^delta
                  P_(t,t+s)H_u(t+s,.)(z)ds.             (DGS3)

Both parameters are held fixed in this definition. Put E_u=H_u-F.
The exact extended-generator action from DGW is

    K_(delta,u):=D_QG_(delta,u)
      =[P_(t,t+delta)H_u(t+delta,.)-H_u(t,.)]/delta.       (DGS4)

Its meaning is the fixed-stage classical approximation and limiting
martingale identity specified in DGW; it is not a separate classical
transport equation for G.

## 2. The positive time-drop lemma

Fix an actual starting phase (a,z), and let

    m_F(s)=E_(a,z)F(s,Z_s),        a<=s<=T_1.

This function is nonincreasing, and its total drop is at most W(a,z):

    0<=m_F(a)-m_F(s)<=F(a,z)-U(a,z)=W(a,z).              (DGS5)

Indeed F>=U and U is harmonic before reward support. For any fixed
r>0 and b+r<=T_1, the exact time change gives

    int_a^b [m_F(t)-m_F(t+r)]dt
       =int_a^(a+r)m_F(s)ds-int_b^(b+r)m_F(s)ds
       <=r W(a,z).                                     (DGS6)

The quantity is nonnegative. Equivalently, each piece of the positive
Stieltjes drop of m_F is counted for a time length at most r. The
identity remains valid if the two displayed boundary strips overlap.

At EVERY current state, supermartingality gives
F(t,z)-P_(t,t+r)F(t+r,.)(z)>=0. Thus DGS6 bounds the integral
of the absolute value of that signed semigroup difference along
the actual law. No absolute value was passed through an unsigned
telescoping expression.

## 3. Uniform absolute generator work

Decompose the exact action into

    K_(delta,u)
       =[P_delta F-F]/delta
          +[P_delta E_u-E_u]/delta.                    (DGS7)

The first term is nonpositive pointwise. By DGS6 its expected
absolute time integral from a to b is at most W(a,z). For the other
two terms, the same-law conditional expectation and time shift give

    E int_a^b |P_(t,t+delta)E_u(t+delta)(Z_t)|dt
       <=E int_(a+delta)^(b+delta)|E_u(s,Z_s)|ds
       <=C u W(a,z),                                   (DGS8)

using DGS1--2. The unshifted term has the same bound. Consequently

    E_(a,z) int_a^b |K_(delta,u)(t,Z_t)|dt
       <=C(1+u/delta)W(a,z),       b+delta<=T_1.         (DGS9)

In particular u=kappa_ref delta, with fixed kappa_ref>0 and
u<=U_*, gives a bound UNIFORM as delta decreases. Since
W<=Psi=F^+-F^- for the same-reward two-sided gap of NCG, the right
side may also be replaced by C Psi(a,z). This conditional-potential
form is stronger than merely averaging an O(d_j) source estimate.

## 4. First-order native closeness to the instantaneous smoothing

The nonsmoothed part of the average has a fixed sign:

    F-(1/delta)int_0^delta P_sF ds >=0.

Apply DGS6 for each s in [0,delta], then integrate s. The expected
time integral of this nonnegative difference is at most
(delta/2)W(a,z). The averaged E_u contribution is at most
C u W(a,z), by the same time-shift calculation as DGS8. Hence

    E_(a,z)int_a^b |G_(delta,u)-F|(t,Z_t)dt
                 <=C(delta+u)W(a,z),
    E_(a,z)int_a^b |G_(delta,u)-H_u|(t,Z_t)dt
                 <=C(delta+u)W(a,z).                   (DGS10)

For u=kappa_ref delta this is O(delta W), not just O(W).
There is no assertion of that extra delta at a single instantaneous
receiving point; DGS10 is a future time-integral potential from every
actual starting phase.

## 5. The smoothing/averaging parameter derivative

Holding u fixed, differentiation of the upper integration limit gives

    partial_delta G_(delta,u)
       =[P_delta H_u-G_(delta,u)]/delta.                (DGS11)

For F alone, P_sF(t+s) is nonincreasing in s at every starting state.
Its contribution to DGS11 is therefore nonpositive. At the actual
starting law, DGS6 with the shift from s to delta bounds its expected
time integral in absolute value by

    delta^(-2)int_0^delta (delta-s)W(a,z)ds
          =(1/2)W(a,z).

The E_u terms cost C(u/delta)W by DGS8. Thus

    E int_a^b |partial_delta G_(delta,u)|(t,Z_t)dt
                       <=C(1+u/delta)W(a,z).           (DGS12)

Similarly, differentiate the positive average in u. DGS2 and DGS1
justify differentiation under the path/time integral and give

    E int_a^b |partial_u G_(delta,u)|(t,Z_t)dt
                       <=C W(a,z).                    (DGS13)

At any fixed positive u these derivatives also follow directly from
the smooth reference kernels. The uniform DGS2 bound supplies the
integrable dominating function needed for the whole fixed scale
interval; no derivative of the actual transition law is taken.

Therefore the coevolving parameter family

    Ghat_delta=G_(delta,kappa_ref delta)

satisfies

    E int_a^b |dGhat_delta/delta|(t,Z_t)dt
                       <=C_(kappa_ref)W(a,z).          (DGS14)

The stable semigroup and Student power-scale variants both satisfy
this estimate. It is a derivative of an independent diagnostic
parameter at fixed physical (t,x,v), not the physical source age.

## 6. Full physical square and the difference from F

DAF's pointwise comparison gives

    |Ghat_delta-F|<=C W,
    |Ghat_delta-i|<=C h_i,
    h_0=F,           h_1=1-U.                          (DGS15)

Apply the classical square identity of DGW9, then use DGS9 instead
of the crude d_j/delta bound. The endpoint at b is bounded by
C h_i(a,z), and |Ghat_delta-i|<=1. Fatou in the full jump integral
therefore gives, uniformly in delta,

    E_(a,z)int_a^b Gamma_Q Ghat_delta dt
                          <=C h_i(a,z).                (DGS16)

There is also a conditional difference-energy estimate

    E_(a,z)int_a^b Gamma_Q(Ghat_delta-F)dt
                          <=C W(a,z).                  (DGS17)

To verify it without assuming a classical equation for F, use the
NGB classical approximants F_n, with D_QF_n=-J_n before T_1, and
the corresponding Ghat_(delta,n). Their difference D_n has action
K_n+J_n. Its square identity bounds the jump-square integral by

    E D_n(b)^2 + 2E int_a^b |K_n|dt
                         +2E int_a^b J_n dt,

because |D_n|<=1. The limiting endpoint is at most
C E W(b,Z_b)<=C W(a,z), by DGS15 and 0<=W<=1. The K_n term passes
by bounded convergence at each fixed positive delta, and is bounded
by DGS9. The last term is at most F_n(a,z)-U(a,z), since F_n>=U.
Full-mark Fatou proves DGS17. No prelimit full-curvature estimate
outside the controlled annulus is silently used in this argument.

After averaging the unchanged native source, DGS9--17 have their
respective right sides bounded by C d_j (and C delta d_j in DGS10).
All constants remain independent of delta when the scale ratio is fixed.

## 7. Honest conversion to a horizon rectangle

The preceding estimates are for each FIXED delta, integrated over
physical time. They cannot be evaluated on an arbitrary variable
delta(t) diagonal for free. There is, however, an exact useful
conversion when the artificial horizon is also integrated.

Put delta=T-t and u=kappa_ref(T-t), and integrate over

    S<=t,       0<T-t<=delta_max,       T<=T_1.

The change of variables (t,T) to (t,delta) has Jacobian one. For each
delta its physical-time slice is precisely of the allowed form
b+delta<=T_1. Tonelli therefore converts DGS9, DGS14 and DGS16
into C delta_max d_j bounds on this complete horizon rectangle.
DGS10 likewise gives

    int int E[|G_(T-t,kappa_ref(T-t))-H_(kappa_ref(T-t))|
                              /(T-t)] dt dT
                        <=C delta_max d_j.             (DGS18)

In the coevolving field its actual generator includes the additional
parameter action -partial_delta G-kappa_ref partial_u G. Both it
and the fixed-parameter action are paid by the same rectangle argument.
This retains the physical-time/horizon distinction. No logarithmic
age measure, unintegrated horizon, or arbitrary predictable scale
is substituted for the displayed Lebesgue dt dT measure.

## 8. Remaining obligation

Ghat_delta has arbitrary-stopping near-bit fidelity and uniform
native extended-generator/full-square work. It is O(delta d_j)
close in actual occupation to a velocity-smooth field, and its
coevolving scale derivative is paid with the same linear native
error. DGS18 is an exact interface for a current whose mismatch
appears with one inverse horizon age and the displayed averaging.

These results still do not give a pointwise velocity score or
unweighted A_gG. They do not turn DGS10 into an instantaneous
receiving-curvature trace or justify a reference kinetic future.
Any use in the full covariance current must keep its exact test,
weights and source/endpoint faces. The target remains unresolved.

## Exact dependencies and provenance

- DAF v1, `5ab9e7347759e0ceb81538c13a290a2d068fc5f6`.
- DGW v1, `0e483b4b2d69e95a7c42f7e25258e30154634779`.
- SVS v1, `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`.
- VSC v1, `0e8dbfa7bfd2da5b545a44c4989a5ad0b2361f6d`.
- NGB v2, `2c07b3240b5265ba83bfe59e03f373e114d57ef8`.
- PSM v1, `a587239eee669bbd9123bab553df0b750a4c59f7`.
- NCG v1, `6ab5fe9211e61239379e37d3895fc1ce0b2e60d1`, only for the
  optional substitution W<=Psi and subsequent conditional-potential use.

The uniform generator telescope and O(delta d_j) closeness were
derived by /root/independent_route. /root/repo_setup independently
identified the coevolving stable-age derivative and the stronger
conditional W/Psi formulation; both are checked explicitly above.

