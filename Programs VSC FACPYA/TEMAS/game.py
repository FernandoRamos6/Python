require "minitest/autorun"
require "./fixed_number_generator"
require "./game"

class GameTest < Minitest::Test
  def setup
    # el número a adivinar siempre va a ser 5
    generator = FixedNumberGenerator.new(5)
    @game = Game.new(generator)
  end

  def test_constructor_initializes_num_attempts_and_found
    assert_equal 0, @game.num_attempts
    assert_not @game.found
  end

  def test_increments_num_attemps_on_failed_attempt
    @game.attempt(4)

    assert_not @game.found
    assert_equal 1, @game.attempts
  end

  def test_found_is_updated_when_number_is_guessed
    @game.attemp(5)

    assert @game.found
  end
end

require './random_number_generator.rb'

class Containder
  attr_reader :num_attempts, :found

  # recibe un objeto que responda a generate, por defecto va a ser RandomNumberGenerator
  def initialize(number_generator = RandomNumberGenerator.new)
    @number = number_generator.generate
    @num_attempts = 0
    @found = false
  end

  ...
end