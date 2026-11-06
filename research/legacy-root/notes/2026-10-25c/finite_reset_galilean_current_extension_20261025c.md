# Full finite-reset laws retain the signed Galilean current

Date: 2026-10-25. Author: /root/solution_overlap.
Status: auxiliary extension, author checked; independent review requested.

This addendum extends the frozen SGC/SWG formulas beyond their original-
path Cox representation. It explicitly retains every finite added-reset
term. It does not change the scope of the already audited source files.

## FGC1. Generator and unweighted current

Let an actual backward comparison law have generator

    G_C=-partial_s-v partial_x+L_K+J_r,

where K is the original full increment-even stable kernel, while J_r is
any predictable nonnegative added jump mechanism of total rate at most
J_max. It may be disabled by a likelihood cap and need not be even. Stop
in the same bounded source cylinder. All original jumps remain present.

Construct SGC's B_v(z), M,Q,C and integrated sign observable A_F using
the ORIGINAL K component. The identity for G_C A_F is exactly

    G_C A_F=G_K A_F+J_r A_F.

Since A_F is bounded by ||F||_infinity,

    |J_r A_F|<=2J_max||F||_infinity.                (FGC1.1)

Moreover J_r A_F is a signed receiving-phase source: insert

    A_F(v')-A_F(v)=integral H(u)F(s,x-us,u)
                         [sign(v'-u)-sign(v-u)]du.

Thus the positive current (C,M+Q_S,-Q) retains a finite-divergence identity
under the FULL controlled law, with this additional signed source kept.
SGC's compensated positive BV_y bound gains at most 2J_max T in its
constant. Its joint absolute continuity and oblique-current bounds remain
unchanged in form because they used the bounded source, the original even
kernel, and nonnegativity, not absence of finite added jumps.

## FGC2. The actual solution product has an extra drift cost

The original solution satisfies

    G_K f=-h_solution,
    G_C f=-h_solution+J_r f.                        (FGC2.1)

This added term must be retained. Let Gamma_C=Gamma_K+Gamma_J, and let

    Energy_C=E_controlled integral_0^tau Gamma_C(f)dr.

The full product rule is

    G_C(f A_F)
      =f G_K A_F+f J_r A_F-A_F h_solution
                    +A_F J_r f+Gamma_C(f,A_F).     (FGC2.2)

Include f J_r A_F in the exact outgoing source R_f^out. The remaining
added drift is energy-paid:

    |J_r f|^2<=J_max Gamma_J(f),
    E_controlled integral |A_F J_r f|dr
                  <=||F||_infinity sqrt(J_max T Energy_C).      (FGC2.3)

Also Gamma_J(A_F)<=4J_max||F||_infinity^2. Together with audited SWG1,

    E_controlled integral |Gamma_C(f,A_F)|dr
        <=C_H sqrt(T Energy_C)||F||_infinity,        (FGC2.4)

where C_H now also depends on J_max. The source h_solution costs
eta T||F||_infinity. Incoming replacement is still dominated by the
ORIGINAL K and is therefore paid by Energy_K<=Energy_C. Consequently the full-law
receiving-current identity has the same form

    |<J_f^in,grad F>-R_f^out(F)|
      <=C sqrt(T Energy_C)||grad F||_infinity
          +[eta T+C sqrt(T Energy_C)]||F||_infinity. (FGC2.5)

Its boundary data are the actual full-law stopping records. Thus CLR's
full controlled-law energy may be inserted directly in this addendum,
with no assertion that G_C f=-h_solution. All capped or history-dependent
activation is handled through the same predictable compensators.

## FGC3. Quadratic pressure and ordinary Galilean phase UI under the same law

The shifted bounded clipped-affine test used in GPR has bounded original
generator. Its added generator satisfies

    |J_r ell_D(V-u)|<=2J_max||ell_D||_infinity.

Hence the quadratic ray BV proof applies to the actual law of K+J with
only a constant change. The receiving-parameter derivative in GJB is still
exact: its external u is independent of the already specified underlying
law and its compensators. Therefore quadratic pressure records drawn from
this full controlled law retain joint BV in (y,u) and uniform L2 density.

Introduce an ordinary bounded-rate observation/reset clock with fresh
smooth H on top of that same underlying law. Its pre-observation path
keeps both K and every existing J jump. Comparing its survival to the
quadratic-pressure observation clock, or repeating the same bounded-
hazard moment test, gives GUI's near/far split on this SAME law. Thus its
ordinary Galilean phase record has uniform weak L^(6/5) density.

This is not an estimate for the original law after deleting its reset
jumps, nor for a different retained/killed construction. If a cap removes
a submeasure of this ordinary record, the estimate passes to that sublaw.
No fractional-pressure extension is needed for this quadratic conclusion.

## FGC4. Remaining limitation

The added finite mechanisms preserve the derived signed current and its
actual solution-energy budget. They do not provide a physical-clock
observability theorem. All phase uniform-integrability statements above
still forget the record clock; the common-clock interface remains open.
