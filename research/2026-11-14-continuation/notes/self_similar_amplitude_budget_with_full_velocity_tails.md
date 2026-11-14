# Self-similar amplitude budgets with full velocity tails

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **SAT**, version 1.
Status: positive finite-prefix all-tail extension at gamma=1.
Independent audit requested. No uniform infinite-prefix bound or
native nonproduct theorem is claimed.

SAC's dependence on a bounded velocity support is only logarithmic.
Keeping that dependence explicit and paying the exact truncation
error gives a log-log cutoff bound for a velocity probability with
one positive moment. For an arbitrary velocity probability, the
amplitude integral is still sublinear in the logarithmic age range.
The complete stable observation and full original velocity prior
are retained in the final statement.

## 1. Exact frozen experiment

Keep SAC's fixed strongly separated spatial self-similar probability
m_x, its maps without rotations, 0<kappa_0<kappa_1, 0<sigma<2, and
finite H>0. Now m_v is ANY probability on R^d. First take a bounded
velocity label c(v), |c|<=B, and let V_c(h,kappa) be the original
full-prior quadratic potential from SAC. For 0<h_f<H put

    L=log(H/h_f),
    I(h_f)=int_(h_f)^H [V_c(h,kappa_0)-V_c(h,kappa_1)]dh/h.

For every R>=1, with delta_R=m_v{|V|>R},

    I(h_f)<=C B^2[1+log(1+R)]+6B^2 L delta_R.          (SAT1)

Here C is independent of R, h_f, and m_v. Its other dependencies
are the fixed SAC spatial, amplitude, and H data.

Consequently, if M_p=int |v|^p dm_v<infinity for some p>0,

    I(h_f)<=C_p B^2[1+log(1+M_p L)].                  (SAT2)

In particular this is O(log log(1/h_f)) for a fixed moment bound
and fixed H. Without ANY moment assumption,

    I(h_f)/log(H/h_f) ->0 as h_f down to0.             (SAT3)

Neither statement asserts that I(0) is finite.

## 2. Explicit bounded-support constant

For a probability supported in |V|<=R, choose SAC's cylinder
constant C_0 between structural multiples of 1+R; then
R<=g C_0/8. The main stopping-line bound is

    N_* log(1/r_min)B^2,

which is independent of C_0 and R. The complete stable decoding
tail is at most C kappa h/C_0^sigma. Its dh/h integral on
0<h<1/C_0 is at most C C_0^(-sigma-1)B^2. The remaining age
interval 1/C_0<=h<=H has logarithmic length at most
log_+(H C_0) and potential gap at most B^2. Thus the exact
bounded-support proof gives

    I_R(0)<=C B^2[1+log(1+R)].                        (SAT4)

The same bound holds for a finite subprobability with that support,
by normalizing it and multiplying the potential back by its mass.
Zero mass is interpreted as a zero potential. No inverse retained
mass appears in SAT4.

## 3. Pay the full-prior truncation before optimizing

Let mu=m_x tensor m_v and mu_R=1_(|v|<=R)mu. The latter is used
only as a comparison experiment. At each h,kappa let p,q be the
full output density and numerator and p_R,q_R their truncated
counterparts. Positivity and stable convolution give exactly

    ||p-p_R||_1=delta_R,
    ||q-q_R||_1<=B delta_R.

Both pairs lie in the cone |q|<=Bp. SAC14's perspective bound
therefore gives

    |V_c(h,kappa)-V_(c,R)(h,kappa)|<=3B^2 delta_R.      (SAT5)

Apply this at both amplitudes and integrate over the full finite
logarithmic age range. The total error is at most 6B^2 L delta_R.
Combining with SAT4 proves SAT1. This error is displayed rather
than dropping the velocity tail or claiming that its posterior
contribution is bounded by its mass pointwise at an output.

If a p moment is finite, delta_R<=M_p R^(-p). Choose

    R=(1+M_p L)^(1/p)>=1.

Then L delta_R<=1 and
log(1+R)<=log2+p^(-1)log(1+M_p L), which proves SAT2.
If no moment is known, first fix R in SAT1 and let L grow.
Its first term divided by L vanishes, leaving a limsup at most
6B^2 delta_R. Every probability is tight, so letting R grow
proves SAT3. Nonnegativity of every amplitude gap supplies the
matching lower bound zero.

## 4. Phase labels with finite spatial martingale tail energy

The same argument applies to SMT's phase label c(x,v), provided
|c|<=B and D_x(c)<infinity for the FULL product prior. It gives

    I(h_f)<=C[B^2(1+log(1+R))+D_x(c)]
                                      +6B^2 L delta_R. (SAT6)

Indeed the constants in SMT's prefix-mean telescope and residual
tail sum are independent of C_0. Only its coarse interval has
the logarithmic R dependence. On a truncated velocity prior,
the unnormalized spatial tail energy is at most the full
D_x(c): spatial conditioning at a fixed v is unchanged. This
is why normalizing the truncated probability causes no hidden
loss in SAT6.

Thus SAT2--3 hold for such phase labels with the additional
fixed term C D_x(c). A positive velocity moment is used only to
turn the explicit tail bound into a quantitative log-log rate.
For arbitrary measurable phase labels with infinite D_x(c), no
claim follows from SAT6.

## 5. Scope and preservation of the complete experiment

Every final left side in this note uses the FULL original velocity
prior and the FULL real stable observation. Truncation is an
auxiliary comparison with the complete finite-prefix error SAT5.
SAC's uniform spatial-mollification comparison may be added with
its bounded cost, and SMT's carried-label convention applies when
the label also depends on x. Uniform positive moments of a family
give uniform constants in SAT2.

This remains a gamma=1 quadratic-potential theorem for the specified
self-similar product prior. It does not give BSD's gamma>1 density
fine face, an arbitrary phase-dependent kinetic occupation bound,
or a uniform all-age estimate for a general nonproduct native law.
The log-log growth in SAT2 should not be reported as a constant.

Exact dependencies:

- SAC v1, `db3b43fa486703db4441ba5622aa88b66d6ad825`.
- SMT v1, `84fb78795e74c6a8254fd4b95bbaf190688b0ddb`.
- SAC/ACP audit, `0793cbd629d45cb72439a184a1f0f15b1d393ba5`.

Provenance: this author isolated the explicit support-radius
dependence in SAC, retained the full-prior perspective comparison,
and optimized its tail error. The bounded-support cylinder method
is due to root and /root/independent_route as recorded in SAC.
