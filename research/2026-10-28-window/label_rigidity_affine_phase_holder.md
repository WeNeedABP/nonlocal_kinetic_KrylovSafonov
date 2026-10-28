# Uniform Holder estimate for every rigid affine spacetime phase

Date: 2026-10-28. Author: `/root/label_rigidity`; phase geometry independently
derived with `/root/counterexample_probe`.
Status: complete restricted theorem; fresh audit requested.
Input: `planar_stationary_holder_all_velocity_dimensions.md` (PSH1--7),
blob `ca515cb48068f2035f7e33d02cae35c98bcd2384`, independently audited in
`label_rigidity_planar_stationary_audit.md`.

## APH1. Statement and exact scope

Fix d>=1, sigma in (0,2), and 0<lambda<=Lambda. Suppose f satisfies the
exact target hypotheses and, in addition, for one fixed (a,b) in
R x R^d it has the form

    f(t,x,v)=F(a t+b.dot.x,v)

on the whole domain [0,1] x B_1 x R^d. This restriction is on f alone:
the original kernel and source may retain arbitrary allowed dependence on
t,x,v and the full velocity increment. There are alpha>0 and C depending
only on d,sigma,lambda,Lambda, INDEPENDENT of a,b, such that

    ||f||_(C^alpha((1/2,1)xB_(1/2)xB_(1/2)))
       <= C (||f||_(L^infinity([0,1]xB_1xR^d)) + ||h||_infinity).

Thus all rigid traveling planar classical counterexample sequences are
excluded uniformly, even with unbounded propagation speed or changing
phase direction. This is not the unrestricted theorem for arbitrary
spacetime dependence.

Write M for the global essential supremum and H for the source norm.
Clip on the receiving strip to obtain pointwise global bounds, as in PSH1.
For b nonzero, rotate coordinates and absorb |b| in F to reduce to

    q=c t+x_1,     c=a/|b|,
    (v_1+c) F_q between M^-F-H and M^+F+H.             (APH1.1)

The q interval realized by the original cylinder is

    I_c=(-1,1+c) if c>=0,       I_c=(c-1,1) if c<0.

For every interior q in I_c the discarded (t,x_perp) fiber has positive
measure. Fubini therefore transfers the two original extremal inequalities
to almost every (q,v) in I_c x B_1. Local classical derivatives of F there
are recovered by fixing t and varying x_1 inside a neighborhood of any
representation of q by an interior spacetime point. The extremals depend
only on F(q,.) and hence do not retain the discarded variables.

## APH2. Bounded speeds: uniform grazing-plane argument

Assume |c|<=3/4. For every output point t in (1/2,1), |x|<1/2,
its q=c t+x_1 has distance at least 1/2 from BOTH endpoints of I_c.
Indeed, for c>=0 the output q lies between c/2-1/2 and c+1/2;
for c<0 it lies between c-1/2 and c/2+1/2.

For every output velocity v_0, define its grazing anchor

    v_* = (-c,v_02,...,v_0d).

The anchor has norm at most sqrt(13)/4<1. Thus all anchors have the
same strictly positive distance
m_*=1-sqrt(13)/4 from the boundary of the classical velocity ball.
Translating by v_* changes v_1+c into the new first velocity coordinate.
The fixed-crossing/oscillation argument PSH2--5 consequently applies at
every (q_0,v_*) with one uniform initial velocity radius R>0 and initial
q radius R^(1+sigma), chosen from m_* and the q margin 1/2. In detail,
the rescaling

    q=q_0+R^(1+sigma) Q,       v=v_*+R V

gives exactly the PSH streaming term V_1 partial_Q, unchanged ellipticity,
and source R^sigma H. Its globally bounded receiving strip is available
throughout the rescaled q interval. The PSH nested-interval proof gives
the uniform grazing envelope

    osc_{|q-q_0|<r^(1+sigma), |v-v_*|<r} F
       <= C(M+H) r^beta,        0<r<=R_0,              (APH2.1)

where beta in (0,min{1,sigma}), R_0 and C are structural. This explicitly
uses the PSH argument locally; it does not apply PSH1 to a shifted output
ball that might lie outside its stated output region.

At an output base with A=|v_01+c|>0, use the exact non-grazing scaling

    q=q_0+(v_01+c) r^sigma tau,     v=v_0+r y,
    r=A/16.

For sufficiently small structural A the comparison neighborhood lies in
the classical domain and (APH2.1) supplies the amplitude (M+H)A^beta
and the full receiving envelope C(1+|y|)^beta. The transformed positive
multiplier is (v_01+c)/(v_1+c), between 4/5 and 4/3 on |y|<4.
The cutoff and ordinary d-dimensional parabolic theorem in PSH6 therefore
give its local Hölder estimate with this small amplitude. For A bounded
below by a structural constant, use one fixed small velocity radius,
amplitude M+H, and a fixed q-time length; A<=5/4 and all domain margins
are uniform. The same parabolic theorem gives a uniform estimate there.

The pairwise patching in PSH7 now uses

    D=|v-w|+|q-p|^(1/(1+sigma)),
    A=max{|v_1+c|,|w_1+c|}.

If D is small and D>=epsilon A, both points lie in a grazing box around
(q,(-c,v_perp)) of radius C_epsilon D, so (APH2.1) applies. If
D<epsilon A, use the non-grazing estimate at the point with shifted
normal speed A. Decrease beta below its parabolic exponent. Exactly as
in PSH7, this gives

    |F(q,v)-F(p,w)| <= C(M+H) D^beta                    (APH2.2)

for all output points. Large D is absorbed by M. Since
|q-p|<=|x-y|+(3/4)|t-u|, this implies the asserted Euclidean estimate
with exponent beta/(1+sigma), uniformly in |c|<=3/4.

## APH3. Large speeds: a uniformly nondegenerate parabolic time

Assume |c|>3/4 and set

    tau=q/c=t+x_1/c,       G(tau,v)=F(c tau,v).

The realized interval is

    J_c=(-1/|c|,1+1/|c|).

Every output tau has distance greater than 1/2 from its LEFT endpoint:
tau>1/2-1/(2|c|). The transformed sandwich is

    (1+v_1/c) G_tau between M^-G-H and M^+G+H.          (APH3.1)

At every output velocity v_0 in B_(1/2), on the neighborhood
|v-v_0|<1/16 one has |v_1|<9/16 and therefore

    1/4 < 1+v_1/c < 7/4.

Dividing by this POSITIVE coefficient gives ordinary parabolic extremal
inequalities with structural ellipticity and source bounds. Choose a
fixed velocity cutoff supported inside that neighborhood and equal to one
on a smaller one. Its collision error at still smaller bases is bounded
by C M; no derivative or continuity of the original coefficient is used.
The cutoff has compact support in the classical region, so its extremals
and time derivative are continuous and the a.e. sandwich becomes pointwise.
The primary ordinary parabolic theorem used in PSH6 applies on a fixed
backward cylinder ending at any chosen output tau, using the uniform past
margin. It yields a uniform local bound in the metric

    |v-w|+|tau-rho|^(1/sigma).

For nearby output pairs, take the cylinder ending at the larger of their
two tau values. Both points are in its smaller output cylinder after
choosing one fixed small-distance threshold. The global bound covers
larger distances. Finally

    |tau-rho| <= |t-u|+(4/3)|x-y|

uniformly over all these speeds. The parabolic estimate therefore implies
a structural Euclidean exponent (decreased if necessary to match APH2).
No future-time margin at physical time one is required.

## APH4. Degenerate phase and conclusion

If b=0 and a is nonzero, f is spatially homogeneous and its original
equation gives the ordinary velocity parabolic extremal sandwich directly
in physical time t. The same cutoff theorem on t>1/2 gives the required
structural estimate. If a=b=0, f is independent of t and x and satisfies
the same parabolic inequalities as a time-constant function, so that
argument still applies.

Taking the minimum of the positive exponents in the two regimes proves
APH1 with constants independent of the affine phase. The local source and
kernel dependencies remain exactly those permitted in the original target.
