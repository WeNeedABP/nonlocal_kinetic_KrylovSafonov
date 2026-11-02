# The joint kinetic observation scale retains a logarithmic birth cost

Date: 2026-11-02. Author: `/root/stable_diagnostic`.
Status: exact source-budget obstruction and cap-correct observation
calibration. It is not a counterexample to the lower-elliptic kinetic
law or to the target Holder theorem.

## JBO1. The tempting scaling and its unremoved source term

One might take velocity scale R_h comparable to h^(1/sigma) and
spatial scale S_h comparable to h R_h. The normalized Student shear
then has size R_h/S_h comparable to 1/h. An optimal stable collision
bound of order R_h^(-sigma) would also be of order 1/h. A joint weak
limit of the raw full-phase source pair can in principle reveal its
singularity without the fixed-R, fixed-h spatial-diagonal argument.
These observations do not pay the finite accepted A birth state.

The actual TSO A state term contains the receiving birth weight b/h
times the change of the entropy test across the accepted physical
velocity jump w_A. Student moderation and the relative test give

 |log(1+r)(z+(0,w_A))-log(1+r)(z)|
          <=C_d log(1+|w_A|/R_h)

for the fixed current-velocity observation (with harmless additive
constants or the equivalent 1+|w_A|^2/R_h^2 form). The resulting
source-state budget is therefore of the scale

    h^(-1) log(1+|w_A|/R_h).                       (JBO1)

At a fixed nonzero transverse mark size and R_h=h^(1/sigma), it
has the unbounded logarithmic factor log(1/h). Multiplication of the
entropy balance by h does not remove that factor. For a full-phase
observation one must additionally retain its covariance geometry;
it does not improve this fixed-velocity source budget automatically.

This term is the receiving finite birth state from TSO, separate
from the terminal incoming running-source value bounded by C/h.
The latter cannot be substituted for the former: the complete actual
state/source accounting contains both in their distinct roles.

## JBO2. A finite-cap calibration realizes the logarithm

Work in velocity dimension d with a fixed nonzero w. For 0<h<1/2 let

    mu_h=(1-h)delta_0+h delta_w,  nu_h=delta_w,
    h nu_h<=mu_h.

Let p_R be the degree-three Student velocity density. The observed
ratio is

 r_h(v)=p_R(v-w)/[(1-h)p_R(v)+h p_R(v-w)]<=1/h.

Choose R=R_h=h^(1/sigma), 0<sigma<2. Under the receiving source
v=w+R_h U with U distributed according to p_1, fix any M>0. On
|U|<=M, for all sufficiently small h,

    p_R(R U)>=c_M R^(-d),
    p_R(w+R U)<=C_w R^3,
    (1-h)p_R(w+R U)/p_R(R U)<=C_(M,w)R^(d+3).

Since (d+3)/sigma>1, R_h^(d+3)=o(h). Thus uniformly on that set

    r_h(w+R_h U)>=1/(2h).

It follows that the receiving source logarithm obeys

 int p_(R_h)(v-w) log(1+r_h(v))dv
    >=P(|U|<=M) log(1+1/(2h)).                    (JBO2)

The cap gives the matching upper bound log(1+1/h). Letting M
increase shows that this integral divided by log(1/h) tends to one.
Thus even with the exact old/recent cap, a receiving observation
budget of order log(1/h) is real, not an artifact of an uncapped
two-Dirac example. A birth rate of order 1/h produces precisely the
unpaid scale in JBO1.

This static pair is only a calibration of the observation/source
estimate. It is not asserted to be a positive-time carrier produced
by an admissible uniformly lower-active kinetic law.

## JBO3. Shrinking the accepted mark changes the singular source

If one instead makes |w_A| comparable to R_h, the moderation factor
in JBO1 is bounded. But then the accepted post-jump source approaches
the pre-jump source in the raw joint weak limit. The fixed nonzero
transverse displacement used to obtain a source singular to the
old graph measure has disappeared. One must establish a new scaled
source-information or carrier argument; the saved qualitative raw
singularity does not persist merely by notation.

Consequently neither kinetic-scale covariance nor a bounded shear
current by itself closes the joint-limit argument. The fixed-size
birth cost, or a new small-mark singular-source mechanism, remains
an explicit obligation.
