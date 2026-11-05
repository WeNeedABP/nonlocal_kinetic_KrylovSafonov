# Polynomially rare original near-meetings support a signed crossing comparison

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; independent audit pending.
This improves the finite-residual exclusion in FRE. It uses the actual
ORIGINAL pair in the final comparison; the controlled RCS law is used
only to certify a quantitative probability for an original state event.
The argument is one-dimensional and does not remove an infinite-rate
state-dependent residual.

Complete inputs read:

- RCS, `randomized_clock_steering_20261026.md`, frozen
  `d6ae69c632fb709a5f86a89c87ed13eea9f96fd9` (separately audited);
- OCG, `one_coordinate_geometric_steering_20261026.md`, frozen
  `0d7cdbfeb77664d6d9e3ed111b870007e93ef84b`;
- ACF, `fixed_window_additive_crossing_20261026.md`, frozen
  `353c00d074207104a0c98cd6889cec545b47fb1b` (separately audited);
- SPR, `short_probe_residual_cost_20261026.md`, frozen
  `13ee6e8aff0c8fe5ef695632228688666473af9d` (separately audited).

All actual-law, classical-observable, exit-jump, and source-consistency
hypotheses of these inputs are retained. Constants below are structural
for that setting. No assertion about a generic measurable-kernel
martingale problem is added.

## ONC1. A strict-margin near-meeting event under the original pair

Use the d=1 start assumptions of RCS: same physical time t_star>=1/2,
|x_i|<=1/2, |v_i|<=1/2, and |x_0-x_1|<=r_0/2. Let P be the independent
original pair, continued through T_star=65r_0, with common inner exit
tau_src from |X_i|<3/4 and |V_i|<3/4. For the geometry use ACF's forward
trajectory convention X_i'=V_i, obtained by spatial reflection.

Set H_*=r_0/16 and I=[G,G+H_*]. Let A be uniform on I, independently of
the entire original pair. For 0<l<=r_0/256 define the STATE event

    F_l(A)={A<tau_src, |X_0(A)-X_1(A)|<=l,
                  |X_i(A)|<=5/8, |V_i(A)|<=11/16 for i=0,1}.

Write m_l=P(F_l(A)). The RCS controlled law Q_l and its likelihood R_l
satisfy E_P R_l^2<=A_l<=C l^(-p), for structural C,p>0. Moreover RCS's
whole good event is contained in F_l(A): OCG's global estimates give
|V_0|<=2/3+3/1024<11/16, |V_1|<=1/2+1/1024<11/16, and
|X_i|<=1/2+(2/3+3/1024)T_star<5/8. Its probability is at least 3/4.
Consequently

    3/4<=Q_l(F_l(A))=E_P[R_l 1_F_l]
                       <=sqrt(A_l m_l),
    m_l>=9/(16 A_l)>=c_0 l^p.                       (ONC1.1)

Only this last original-law probability is used subsequently. The final
source pair has NO added resets and NO likelihood-cap restriction.
In particular, after conditioning on A=r, its physical law remains the
same original pair, and F_l(r) is measurable from its history through r.
The auxiliary tagging flags used to prove ONC1.1 are absent from F_l.

## ONC2. Survive the short probe with a relative, not absolute, loss

Take the ACF receiving intervals [7/8,15/16] and its negative reflection,
source speed bound R_src=3/4, and additive-field tolerance e=1/64. Thus

    c=7/64,    d_l=l/c.

Choose a structural l_0<=r_0/256 small enough that d_(l_0)<=H_*,
d_(l_0)<=1/8, and all ACF inner spatial/time margins hold. For every
r in I, conditional on the original source history through r and on
F_l(r), the standard original large-jump split and compensated-small-jump
maximal inequality give

    P(tau_src<=r+d_l | history through r, F_l(r))<=C_1 l.
                                                        (ONC2.1)

For precision, use a fixed velocity threshold 1/32. Excluding an original
jump larger than that threshold and requiring each original small-jump
martingale increment to stay within 1/32 costs at most C d_l. On this
event both velocities remain below 23/32<3/4. Starting from |X_i(r)|<=5/8,
their displacement by d_l<=1/8 is less than 1/8, so no spatial exit occurs.
The hypothetical exit jump is included in the same estimates. These
conditional compensator bounds are uniform in every admitted history.

Integrating ONC2.1 gives

    P(F_l(A), tau_src>A+d_l)>=(1-C_1 l)m_l.          (ONC2.2)

This relative loss is essential when m_l is small; replacing it by
m_l-C_1 l would discard the useful information in ONC1.1.

## ONC3. Common-field probes launched only at the original near-meetings

Let J=[G,G+2H_*], and take one additive velocity field Z on J with Z_G=0,
independent of A and the entire original source pair. Its density is
k_add(r,w). Assume, as in SPR,

    K=k_add+J_res,    J_res>=0,
    sup_(r,x,v) integral J_res(r,x,v,w)dw<=R_res<infinity.

Shrink r_0 structurally if necessary so that

    q_Z=P(sup_J|Z|>1/64)<=1/4.                      (ONC3.1)

At A=r launch a probe ONLY on F_l(r) and |Z_r|<=1/64. Its receiving
velocity is u+Z_r, with a bounded fresh density for u in the positive
receiving interval if X_1(r)>=X_0(r), and in the negative interval
otherwise. Under the baseline probe law its velocity is u+Z_t.
Stop it at the first spatial crossing of X_1, at r+d_l, at tau_src, or
at its own inner domain/time exit, whichever comes first.

On F_l(r), tau_src>r+d_l, and sup_J|Z|<=1/64, the separated probe and
target speeds force a crossing by r+d_l. Maintained source proximity
after launch is NOT needed: only the initial separation at most l and
the target speed bound enter this assertion. The spatial margins in
ONC2 ensure that this successful probe remains admitted.

The global Z-good event is independent of A and all source events.
Thus the baseline success event S_l, with Z-good retained, satisfies

    P_base(S_l)>=(1-q_Z)(1-C_1 l)m_l.               (ONC3.2)

For l_0 smaller if needed, C_1 l_0<=1/4, hence this lower bound is at
least 9m_l/16. The common-field ACF coarea identity applies after
restricting its admitted launch set to F_l(r). The latter is simply a
measurable restriction of the r integral for each fixed source path.

## ONC4. Original solution budgets and mass-sensitive receiving errors

Let 0<=g<=1 be the same classical observable as in ACF, with original
drift b, |b|<=eta, low initial gap g(start_0)<=epsilon and high initial
gap 1-g(start_1)<=epsilon. Put delta=epsilon+eta T_star in (0,1).
Under the original source pair, the ordinary optional and square
identities give

    E g(r wedge tau_src,X_0,V_0)<=delta,
    E integral_0^(T_star wedge tau_src) Gamma_i(g)dr<=3delta,
    E Y_1^2<=2delta,
    Y_1=sup_(r<=T_star) [1-g(r wedge tau_src,X_1,V_1)]. (ONC4.1)

The last bound follows directly by integrating the original maximal
tail estimate P(Y_1>a)<=min(1,delta/a) over 0<a<1. It does not incur a
logarithmic maximum-gap loss. Common exit values remain in these
identities, including the stopping jump.

At launch, the own-source low value contributes at most delta, since A
is independent and uniform under P. For the receiving change, use the
SQUARED version of ACF4.1 and then Cauchy--Schwarz on the admitted launch
record. Its mass is at most m_l, while its squared receiving difference
is bounded by C delta/H_* after averaging the uniform clock. Hence

    E_base[1_launch g(A,X_0(A),u+Z_A)]
                   <=delta+C sqrt(m_l delta/H_*).  (ONC4.2)

For the high receiving change at a successful crossing, fix both source
paths and the entire Z field on its good event, apply ACF's coarea to the
SQUARE of the receiving difference, and integrate u. The source Gamma
budget gives

    E_base[1_S_l |g(at crossing)-g(tau,X_1(tau),V_1(tau))|^2]
                                          <=C delta/H_*.

Since P_base(S_l)<=m_l, Cauchy--Schwarz yields a first-moment error at
most C sqrt(m_l delta/H_*). Similarly

    E_base[1_S_l Y_1]<=sqrt(2m_l delta).

Combining these estimates with ONC3.2 gives

    E_base[1_S_l g(at crossing)]
              >=9m_l/16-C sqrt(m_l delta/H_*).     (ONC4.3)

Here H_* is structural; it can be absorbed in constants below. Every
velocity sample is evaluated at the SAME crossing state as the probe.
There is no fresh reset or unproved receiving trace at that stopping
time.

## ONC5. Finite residuals and the polynomial exclusion

Use SPR's independent residual proposal clock on the deterministic
relative interval [0,d_l] for each sampled probe. Original optional
stopping, then the no-proposal comparison, gives

    E_base[1_launch g(at probe stop)]
      <=exp(R_res l/c)
             [delta+C sqrt(m_l delta/H_*)+eta (l/c)m_l].
                                                        (ONC5.1)

The source term here is multiplied by the launch mass at most m_l:
every admitted probe runs for at most l/c. Combining ONC4.3 and ONC5.1,
and using nonnegativity to discard other probe stops, proves

    9m_l/16 <= C sqrt(m_l delta/H_*)
       +exp(R_res l/c)
             [delta+C sqrt(m_l delta/H_*)+eta(l/c)m_l].
                                                        (ONC5.2)

Choose

    l=min(l_0,c/(1+R_res)).

Then exp(R_res l/c)<=e. Since eta<=delta/T_star and l<=l_0 is structural,
there is a structural c_2>0 such that ONC5.2 implies

    delta>=c_2 m_l.                                (ONC5.3)

Indeed, if delta>=a fixed sufficiently small structural number, this
holds after reducing c_2 because m_l<=1. Otherwise the last term in
ONC5.2 is at most m_l/16. Divide the remaining inequality by m_l>0 and
put z=delta/m_l. It has the form 1/2<=C sqrt(z)+e z, which forces z to
be bounded below by a positive structural constant.

Finally ONC1.1 and l>=c_3/(1+R_res) give

    delta>=c_4 (1+R_res)^(-p).                      (ONC5.4)

Thus the finite-residual near-extremal threshold can be chosen
POLYNOMIAL in the rate, improving FRE's exponential sufficient threshold.
All constants and p are independent of R_res. The comparison uses the
uncontrolled original source pair throughout ONC2--5.

## ONC6. Precise full-class limitation

This argument does not give a generic crossing-density estimate for
full state-dependent infinite-activity noise. The actual source paths
retain all such noise, but the source-specific probe comparison in
ONC5 still requires a FINITE residual proposal rate.

The improved polynomial threshold changes the truncation bookkeeping.
For a residual cutoff epsilon with R_res<=C epsilon^(-sigma), ONC5.4
has scale epsilon^(sigma p), rather than FRE's exponential scale. A
classical symmetric small-jump consistency bound B epsilon^(2-sigma)
would therefore be sufficient only if its full quantified error can be
made smaller than that threshold. No favorable inequality between
2-sigma and sigma p is proved here; p is the structural likelihood
exponent supplied by RCS, and B is not a uniform derivative bound.
One cannot infer a full-class limit merely from both powers being
positive. The actual infinite-residual comparison remains open.
